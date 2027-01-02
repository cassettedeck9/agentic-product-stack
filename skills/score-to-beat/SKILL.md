---
name: score-to-beat
description: Improve one thing by hill climbing it to a score. Agree on what great looks like, go wide with very different versions, let a person pick, then climb in short rounds that a separate AI judges, and stop when the score stalls. Use whenever someone wants something taken from a 6 to a 9, says to keep iterating until it reaches a score, wants AI to keep improving something overnight or while they're away, mentions hill climbing or a score to beat, or wants to pick up an earlier run. Works for pages, designs, flows, specs, roadmaps, stories and ideas. Not for a quick fix, or for a few options to look at.
---

# Score to Beat

AI goes wide, a person picks, and AI climbs from there. The score keeps every round honest, but it's only one part. The bigger win is getting lots of different ideas in front of a person, who steers with taste, judgment and creativity.

You run the show, and helpers (subagents) build and judge. Every step you take rereads this whole conversation, so keep it small: leave big files and pictures to the helpers, and ask each one to report back in under 150 words. If the app has no helpers, do the jobs one at a time and judge in a new session.

## Ask only what's new

- **Read before you ask.** Start with the project's `INDEX.md` if there is one. Then read the files this skill names, plus the product's `decisions.md` and the feature's folder if they exist. Skip anything marked as replaced or out of date.
- **Never ask what's already answered,** in a file or in this conversation. Say the answer you're using in a few words, so they can correct it. If a file says something is undecided, leave it unless you can't finish without it.
- **If something new clashes with a decision,** show both and ask, "Is this still right?"
- **Ask one question in each message,** and put it last. When people get two, they often answer one. They can still answer or comment on as much as they like. A draft or a set of options to react to counts as one question, but give a choice only they can make its own message.
- **If they answer something else,** ask again only if you can't go on without it. Otherwise use your best guess and say so. A guess or a silence is never their yes.
- **Save what they mention in passing.** If a later step will need it, like "we don't have a design system", put it in the file you're saving.

## Sound like this

Sound like a partner with conviction: short, plain and sure. The lift comes from their idea and what they decide. So no jokes, pep talk, praise for an answer or exclamation marks.

- **Open** with one bold line on why this work matters. Then say what they'll leave with, and how it will go, so they don't get lost. End on your first question, and make it easy to answer. If you can start without one, start.
- **Finish** by saying back what they decided, in bold and in their words, and what follows from it. Then give the file and the next step.
- **Keep everything between plain.** A choice, a price, a risk or bad news gets simple words and no build-up.
- **Only say what's true.** If nothing was decided, or something is still missing, lead with that. Never call a proposal a decision.

Skip the opening for a small request, or when they're picking up earlier work. When Product Workflow is running, it does the opening and the finish.

These show the sound. Write yours from what this person really said and decided:

> **Good is where most work stops. This keeps going.** You'll leave with the best version yet, built from the ideas you liked most. You say what great looks like, I make very different versions, and you pick where to go from there. So, what does great look like here?

> **You kept the reason under each task, and it made the page.** Here's today's version beside the final one.

## Keep the scores behind the scenes

The scores are for you, the helpers and the log. A number doesn't tell a person what got better, and two judges can disagree about the same thing. So in messages and on the review page, show:

- **The work:** a picture of each version, or the part of the document that changed, beside today's.
- **What improved:** two or three things they can see for themselves, such as "Done no longer falls off a small phone."
- **What's still weak,** in plain words.

Leave out scores, counts of checks passed, and lines like "the judge liked this one best". If you recommend a version, give a reason they can see. Share the scores when they ask. If they gave you a number to reach, say in one line at the end whether the judges put it there. Never credit them with a score they didn't give.

## 1. Agree on a one-page brief

Look at the thing the way its audience would. Open the page, don't just read its code. Read any strategy the project already has, such as `foundations.md`, `PRODUCT.md` or `DESIGN.md`, and its inspiration board if there's one for this work, at `inspiration/*/board.md`. Then draft the whole [brief](templates/brief.md) yourself, with your best guess wherever they haven't told you:

- **What** you're improving, and who it's for.
- **The scores:** today's, and the one to beat. Write down theirs only if they gave one. If they didn't set a target, use 9. On the judge's scale, that's the best it has seen.
- **What great looks like:** 8 to 10 yes-or-no checks. If the product or feature has a `behavior.md`, start with the checks in it.
- **What a 9 looks like:** two or three examples from the board, and the one thing each does that well. Leave this out if there's no board.
- **What has to stay,** and what's off the table.
- **How it runs:** whether they'll be around, how many rounds at most (suggest 20), and who judges (step 4).

Show it in one message without the scores, unless they gave you one. Put your guesses first, above all anything you'd lock or rule out that they never mentioned, like "Done stays an outline". Ask them to change anything that's wrong. One yes starts the run and covers all of it, up to its limits. It never covers publishing, merging, sending, paying for or deleting anything.

Save it as `score-to-beat/<name>/brief.md`. It's the run's memory: every helper starts from it instead of from this conversation. So keep it to a page, and update it whenever the person picks an idea or turns one down.

A good check can be answered by a stranger who only sees the finished work. "Says what it costs on the first screen" works. "Has clear pricing" doesn't. Leave taste off the list, because that's the person's part.

Before you change anything, have today's version judged (step 4) and log it as round 0. If the person gave a score and the judge doesn't agree, note both in the log and measure progress from the judge's.

## 2. Go wide

- Start five helpers at once. Give each one the brief and a different idea to chase: a different answer to the problem, not a different color.
- Name each version for what it is, like "One big calculator", never "Option B". People pick faster when the name says what they're looking at.
- Judge each one once, all the same way (step 4).
- Put them side by side on one page, `review.html`, with today's version first. Give each one a picture or a short summary, what it does better than today's, what it gives up, and a link. Ask which one to climb from. If they like something in another one, take that too.
- Write what they picked under Keep, and the rest under Turned down, with their reasons. What a person turns down stays out, however well it scored.

If they only asked for ideas, stop here.

## 3. Climb in short rounds

A round is one new version, built and judged. Round 0 and going wide don't count toward the limit.

Give each round to a new helper with three things: the brief, the best version so far with its judge's notes, and the log, so it doesn't repeat what already fell short.

1. **Fix** the two or three things that would raise the score most.
2. **Check lightly.** It opens, nothing is broken, and it works at its main size.
3. **Judge** it (step 4).
4. **Save** the version and a picture of it, and add a line to `log.md`: round, score, checks passed, what was new, who judged.
5. **Keep it only if it's a new best.** Otherwise the next round starts from the best version again.

A new best passes more of the checks, or passes as many and scores higher. One judge's score can move 0.1 or 0.2 by chance, so have a second judge score it before you count it, and go by the average.

Once a version passes every check, the list can't tell the next ones apart. Turn the judge's biggest fixes into two or three harder checks, mark them as added in the brief, and judge the best version again with the new list. Show the person what you added at the next check-in.

## 4. Judge fairly

- The builder never judges. Best is a different AI: Codex judges what Claude built, and Claude judges what Codex built. Offer that only if the other one is installed here, and do it only if the brief says yes, because it sends the work to another company. Otherwise use a new helper that hasn't seen the work, and note that in the log.
- Give the judge [this note](templates/judge.md) and the finished work: pictures at desktop and phone size, or the document itself. Copy it into a folder with a random name first, because a name like `round-7` gives it away.
- If the brief lists examples of a 9, put their pictures in an `examples` folder beside the work, and use the same ones every round so the scores compare. A different company's AI sees them only if the brief says that's OK, because they can be private screenshots.
- Leave out the score to beat, earlier scores, the round number, what changed and who made it. Knowing any of those pulls the score toward what you hope for.

## 5. Stop when it stalls

Stop climbing at whichever comes first:

- Two judges put it at the score to beat.
- Five rounds in a row without a new best.
- A limit in the brief.
- The person says so.

Don't polish through a stall. In the run this playbook came from, 51 of 74 rounds came after the scores leveled off, and they added 0.1. Show the best version, what's holding it back, and the best ideas from every version so far. Then go wide again from there. Go wide three times at most in one run.

## 6. Bring it together

Ask which ideas to pull through, from any version and not only the top scorer. Combine them into one. Then do all the testing you put off: every size, every link, every state. Judge it one last time.

Show today's version and the final one side by side. Say what improved, each idea you kept and the version it came from, how many rounds it took, and what's still weak. If you stopped because it stalled or hit a limit, say that plainly. The scores at the start and the end go in the log.

## Name the next step

When the work is finished, end with one next step: the skill, why it comes next, and a line they can paste into a new chat, with the file to start from. It's a suggestion, not a question. If you still need an answer, get that first. Skip a step that's already done. If they came here in the middle of other work, send them back to it.

- **It's a design, and it's now the approved one:** Design-to-Build Handoff.
- **It's a design that isn't approved yet:** Design Direction, to finish it.
- **It's a spec, a roadmap or a story:** the skill that made it, so its file gets the new version.
- **It's something else, like a live page:** what it takes to put it live. That needs their yes.

## While the person is away

- If they're still here, finish one full round before they go, so any permission prompts come up while they can answer them.
- Ask the app to keep the computer awake, if it can.
- Don't stop to ask. At a stall, go wide again. Climb from the best scorer yourself, and if the top two are close, have a second judge score both first. Keep every version, so they can overrule you later.
- If a fact is missing, like what a plan includes, don't guess. Keep what's there today, and add it to the questions in the brief.
- Have the review ready when they're back: the best version first, the runners-up beside it, the picks only they can make, and your questions.

## Keep it cheap

- Use the strongest model to build and judge, and a smaller one, such as Claude Haiku or Sonnet, for pictures, link checks and logs.
- Start every helper fresh from the brief. In Claude Code that means a new subagent, not a fork, which would carry this whole conversation along.
- Hand small jobs over as one list, not one at a time. In our test, every helper used about 60,000 tokens just to start, however small its job.
- Save any script you write, for pictures or checks, in the run's folder, so the next helper doesn't write its own.
- Save full testing for step 6.
- At every check-in, say how many rounds you've used and how many are left.

## Pick up an earlier run

Read its `brief.md` and `log.md`, say where it stands in a sentence or two, and carry on from the best version.
