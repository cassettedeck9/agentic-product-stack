# Competitive Review

Know who you're up against, how each one wins, and where there's room for you. AI researches each company and compares them with your product. You decide where you'll be different.

## Start a review

1. Open a session in the project for your product.
2. Type `/competitive-review`, then say what you want:

   ```text
   /competitive-review Who are we up against?
   ```

   Or just say it: "Review our competitors."
3. It suggests who to study. Pick four to six.

In Codex, ask it to use the Competitive Review skill.

| To | Say |
| --- | --- |
| Study companies you already have in mind | "Review these three rivals." |
| Add one | "Add a profile for this company." |
| Bring one up to date | "Refresh their profile. What's changed?" |
| Make sense of news | "They just launched this. Does it matter to us?" |

## What it covers

- **Each product:** its value proposition, everything it offers, and what a normal day with it is like, step by step, with real screenshots.
- **Each company:** brand, vision, financials, strategic focus, target customer and competitive advantage.
- **All of them together:** a feature-by-feature table and the same job done in each one, with your product beside them.
- **What it means for you:** what to match, where each one is weak, what you could own, and two or three bets to choose from.

## Who does what

| AI | You |
| --- | --- |
| Finds the competitors | Pick which ones to study |
| Profiles each one, with links and dates | Add what you know that isn't public |
| Suggests two or three bets, and argues against each one | Choose where you'll be different |
| Saves the rivals' best screens to your inspiration library | Pick which ones go on a board |

## What it saves

In your product's folder, usually `docs/product-wiki/products/<product>/`:

```text
your-product/
├── competitive.md       The whole review, with a short version on page one
├── competitors/
│   ├── rival-one.md     The evidence, with sources and dates
│   ├── rival-two.md
│   └── screens/         Their screenshots
└── inspiration/
    └── library/         Their best few screens, ready for Inspiration Board
```

`competitive.md` stands on its own, so you don't have to open the profiles. Every section has the same five parts as your foundations. The profiles hold the evidence, and grow over time. Keep all of it in a private repo, because the screenshots belong to other companies.

## Works with

- **Product Foundations** tells it who your customer is and how you plan to win.
- **Inspiration Board** starts with the rivals' best screens from this review, so it can spend its time on great work from everywhere else. You pick what stays.
- **Design Remix** goes deeper on the screens for one feature. Start it with the companies you've already reviewed.

## Good to know

- Many companies are private, so revenue often isn't public. It says so instead of guessing.
- It uses public pages only. It doesn't sign up for products, so if you have an account, your own screenshots help.
- It doesn't watch companies in the background. Ask when you want a refresh.

## What you need

A session that can search and open web pages. Without one, it works from pages and files you send.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/competitive-review/` to use it in every project on your computer
- `<your-project>/.claude/skills/competitive-review/` to share it with one project
- `<your-project>/.agents/skills/competitive-review/` for Codex
