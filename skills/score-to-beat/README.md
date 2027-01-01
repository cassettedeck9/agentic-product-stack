# Score to Beat

A playbook for getting one thing from a 6 to a 9 with AI. AI goes wide, you pick, and AI climbs from there, one scored round at a time. [See how our first run went.](https://cassettedeck9.github.io/product-skills/how-it-was-made.html)

## Start a run

1. Open a new session in the project that has the thing you want to improve.
2. Type `/score-to-beat`, then say what to improve:

   ```text
   /score-to-beat Our pricing page is a 6. Get it to a 9.
   ```

   Or just say it: "Run the score to beat playbook on our pricing page."
3. It drafts a one-page brief with its best guesses. Change anything that's wrong, then say yes.

In Codex, ask it to use the Score to Beat skill.

| To | Say |
| --- | --- |
| Leave it running overnight | `/score-to-beat Get our pricing page to a 9. Run it overnight, 20 rounds at most.` |
| Improve something other than a page | `/score-to-beat This product spec is a 6. Get it to a 9.` |
| Get lots of ideas, without the climb | `/score-to-beat Just go wide on our homepage. Five versions.` |
| Pick up where you left off | `/score-to-beat Pick up the pricing page run.` |

## What happens

| Step | AI | You |
| --- | --- | --- |
| 1. Brief | Drafts one page: the goal, the score to beat, what great looks like, the limits. Then a judge scores what you have today, so it can tell what helps | Edit it and say yes |
| 2. Go wide | Makes five very different versions, and shows them beside today's | Pick one, and the parts you like from the others |
| 3. Climb | Improves it in short rounds, each judged by a separate AI | Nothing |
| 4. Stall | Stops after five rounds without a new best, and shows you what improved | Steer, and it goes wide again |
| 5. Finish | Combines the ideas you pulled through, tests everything and reports back | Decide what goes live |

Nothing gets published, merged or sent without your yes.

The scores stay in the background. You see the designs, what got better and what's still weak. Ask if you want the numbers.

## Say what great looks like

Write checks that anyone could answer yes or no from the finished thing. For a pricing page:

- Says what it costs on the first screen
- Shows which plan fits which kind of customer
- Answers "Can I cancel?" before the buy button

Leave taste off the list. That's your part.

## What it saves

Every run gets a folder in your project, `score-to-beat/<name>/`:

- `brief.md`: the goal, the checks, and what you've kept and turned down
- `log.md`: every round's score, and what was new
- every version, with a picture of it
- `review.html`: the versions side by side, with what each one does better

## What to expect

Our first run asked for 9.7. It took 74 rounds, at about $24 a round in pay-as-you-go prices, and the best score was 8.6. This playbook is built to get further with less:

- **It stops when the score stalls.** 51 of those 74 rounds came after the scores leveled off. They added 0.1.
- **It goes wide again instead of polishing.** Four of the nine ideas we kept came from those later rounds.
- **It judges by checklist.** 60 of the 74 scores landed between 8 and 8.4, which told us little about what to fix.
- **It uses smaller models for simple jobs,** like pictures and link checks.

Our first test of the playbook was much smaller: a made-up pricing page, three versions and two rounds, all on Claude Sonnet. The judge's score went from 3.0 to 7.2 in about six minutes, for about $3 at the same kind of prices. A bigger page on a stronger model will take longer and cost more.

## Install

Copy this whole folder to one of these places, then start a new session:

- `~/.claude/skills/score-to-beat/` to use it in every project on your computer
- `<your-project>/.claude/skills/score-to-beat/` to share it with one project
- `<your-project>/.agents/skills/score-to-beat/` for Codex

If you change the playbook here, copy it again.
