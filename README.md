# Product Skills

**Fifteen skills that help you decide what to build, design it and hand it off to be built.** They work in Claude Code and Codex. AI does the research and the drafting, and you make the decisions.

[Install](#install) · [Start](#start-with-the-full-workflow) · [Pick a skill](#pick-a-skill) · [Fix a problem](#if-something-doesnt-work) · [Website](https://cassettedeck9.github.io/product-skills/)

## What's a skill?

A skill is a folder of instructions that teaches your AI how to do one job well. Once it's installed, you start it by name or just ask for what it does. You don't need to write a long prompt, and you don't need to know how to code.

Each of these skills is a guided conversation. The AI asks a question at a time, does the work in between, and stops when there's a decision to make. What you decide is saved as plain text files in your project, so the next skill already knows it.

## Install

Pick the one you use. You only do this once, and you get all fifteen. Use one way only, or you'll see every skill twice.

### Claude

Add them to your Claude account. They'll work in Claude Code, in the desktop app and on the web.

1. Open [your plugins page](https://claude.ai/customize/plugins).
2. Choose **Add**, then **Add marketplace**, then **Add from a repository**.
3. Enter `cassettedeck9/agentic-product-stack`, and choose **Sync**.
4. Open **product-skills** in the list, and add it.

If you don't see these options, your company may have turned them off. The skills save files as they go, so Claude Code is the best place to use them.

To check it worked, start a new Claude Code session and type `/product-workflow`. It shows up as `/product-skills:product-workflow`.

### Codex

Open your computer's terminal and run these two lines, one at a time:

```bash
codex plugin marketplace add cassettedeck9/agentic-product-stack
codex plugin add product-skills@agentic-product-stack
```

Then start a new Codex session. To check it worked, type `$` and look for `product-workflow`.

<details>
<summary><strong>Claude Code, on this computer only</strong></summary>

Open Claude Code in your terminal, type this and press Enter:

```text
/plugin install product-skills --marketplace cassettedeck9/agentic-product-stack
```

</details>

<details>
<summary><strong>Both apps at once, or another AI coding app</strong></summary>

This uses [skills](https://github.com/vercel-labs/skills), a free installer that isn't ours. It needs [Node.js](https://nodejs.org). Run it in your terminal:

```bash
npx skills add cassettedeck9/agentic-product-stack --skill '*' --global
```

It asks which apps to install for.

</details>

<details>
<summary><strong>By hand, or only some of the skills</strong></summary>

1. On this page, click **Code**, then **Download ZIP**, and unzip it.
2. Open the `skills` folder. Each folder inside is one skill.
3. Copy the ones you want, as whole folders:
   - Claude Code: into `.claude/skills/` in your home folder
   - Codex: into `.agents/skills/` in your home folder
4. Start a new session.

To share them with your team, copy them into the same place inside your project instead.

</details>

## Start with the full workflow

Product Workflow takes your idea to a design that's ready to build, in seven steps. It tells you which step you're on, and starts the next skill for you.

1. Make a new folder for your idea, and open Claude Code or Codex in it.
2. Start Product Workflow, and say your idea in a sentence:

   **Claude Code**

   ```text
   /product-workflow I have an idea for a to-do app that tells you what to do first.
   ```

   **Codex**

   ```text
   Use the Product Workflow skill. I have an idea for a to-do app that tells you what to do first.
   ```

3. Answer its questions in your own words. Short answers are fine, and so is "I don't know."

| Step | What you do | Skill |
| --- | --- | --- |
| 1 | Get the idea down | Product Foundations |
| 2 | See what's out there, and **approve your strategy** | Competitive Review |
| 3 | Put the problems in order | Product Outcomes |
| 4 | Collect what great looks like | Inspiration Board |
| 5 | See the whole product | Core Experiences |
| 6 | Design it, and **approve the design** | Design Direction |
| 7 | Hand it off to be built | Design-to-Build Handoff |

You can skip a step or stop anytime. It saves your place, so you can start it again another day and carry on.

## Pick a skill

Only need one thing? Start where you're stuck. You can use any of them on its own.

### From idea to build

| When you're thinking | Use | You end up with |
| --- | --- | --- |
| "I have an idea. Is it the right one?" | [Product Foundations](skills/product-foundations/README.md)<br>`/product-foundations` | A strategy to build on |
| "It makes sense, but nobody feels it." | [Product Narrative](skills/product-narrative/README.md)<br>`/product-narrative` | A story from the customer's side |
| "Everything looks like a priority." | [Product Outcomes](skills/product-outcomes/README.md)<br>`/product-outcomes` | A roadmap of problems to solve |
| "What do we actually need to build?" | [Core Experiences](skills/core-experiences/README.md)<br>`/core-experiences` | One page with every part of your product, and what to build first |
| "How do we beat what's out there?" | [Design Remix](skills/design-remix/README.md)<br>`/design-remix` | A design brief, from the best of your rivals' screens |
| "How should we lay this out?" | [Design Direction](skills/design-direction/README.md)<br>`/design-direction` | A finished design, chosen from five layouts |
| "It's approved. How do I hand it over?" | [Design-to-Build Handoff](skills/design-to-build-handoff/README.md)<br>`/design-to-build-handoff` | Everything an engineer or AI needs to build it |

### At any point

| When you're thinking | Use | You end up with |
| --- | --- | --- |
| "What does great look like?" | [Inspiration Board](skills/inspiration-board/README.md)<br>`/inspiration-board` | Great examples, and why each one works |
| "We're new to this field." | [Domain Deep Dive](skills/domain-deep-dive/README.md)<br>`/domain-deep-dive` | The few findings that should change your approach |
| "Who are we up against?" | [Competitive Review](skills/competitive-review/README.md)<br>`/competitive-review` | Your rivals, and where there's room for you |
| "What happens, step by step?" | [Story Mapping](skills/story-mapping/README.md)<br>`/story-mapping` | One person's story, and a complete first version |
| "Why would anyone come back?" | [Behavioral Psychology](skills/behavioral-psychology/README.md)<br>`/behavioral-psychology` | Yes-or-no checks for how people really act |
| "It's good. Make it great." | [Score to Beat](skills/score-to-beat/README.md)<br>`/score-to-beat` | The best version yet, after rounds of scoring |
| "Will people get it?" | [Synthetic Users](skills/synthetic-users/README.md)<br>`/synthetic-users` | Where people could get stuck, and what to ask real ones |

The `/name` commands are for Claude Code. Type one and pick it from the list, where it starts with `product-skills:`. In Codex, type `$` and pick the skill. In either one, you can also just say what you need, like "Who are our competitors?"

[The Workflow](https://cassettedeck9.github.io/product-skills/idea-to-design-to-build.html) shows how they fit together, from idea to code.

## What gets saved

Everything stays in your own project, as files you can open and edit:

```text
your-project/
└── docs/product-wiki/
    ├── INDEX.md              The page your AI reads first
    └── products/your-product/
        ├── foundations.md    Your strategy
        ├── workflow.md       Which step you're on
        ├── decisions.md      What you decided, and why
        ├── roadmap.md        Problems to solve: now, next and later
        ├── competitive.md    Your rivals
        ├── narrative/        The customer's story
        ├── research/         What AI found, with links
        └── features/         The same, for each feature
```

Your strategy may be private, so keep your project in a private repo. Some skills also save screenshots of other companies' products, which shouldn't be made public.

## What you need

- **Claude Code or Codex.** The skills are free. Your AI plan's normal usage applies, and research or many design rounds use more of it.
- **Nothing else to start.** Inspiration Board and a few helper scripts use Python 3.
- **Figma and Mobbin are optional.** Connect them to your AI app yourself if you want to use them.

## If something doesn't work

| What you see | Try this |
| --- | --- |
| The skill doesn't show up | Start a new session. In Claude Code, you can type `/reload-plugins` instead. |
| Claude Code doesn't understand the install line | Run `claude update` in your terminal, then try again. It needs version 2.1.275 or later. |
| `codex plugin` isn't recognized | Update Codex, then try again. |
| You want the newest version in Claude Code | Type `/plugin`, open **Marketplaces**, pick `agentic-product-stack`, then **Update marketplace**. |
| You want the newest version in Codex | Run `codex plugin marketplace upgrade agentic-product-stack`, then the `codex plugin add` line again. |
| You want to remove them | Claude Code: `/plugin uninstall product-skills`<br>Codex: `codex plugin remove product-skills@agentic-product-stack` |

Still stuck? Paste this into Claude Code or Codex:

```text
Help me install the skills from https://github.com/cassettedeck9/agentic-product-stack. Read its README first, then tell me what to do one step at a time.
```

Or [open an issue](https://github.com/cassettedeck9/agentic-product-stack/issues) and say what you saw.

## About

Made by Brenden Fitzgerald. There is no open-source license for now.

The skills stop at a design that's ready to build. For writing specs, tickets and code, the workflow uses [Matt Pocock's skills](https://github.com/mattpocock/skills), which are separate and have their own license. Product names mentioned here belong to their owners, and none of them endorse this project.
