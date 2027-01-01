# Example: a small to-do app

This is from a trial run on December 29, 2026. The app is made up. The studies are real. The person's domains and answers were filled in for the trial, so they aren't a real customer's or a real team's. It's shortened: one finding, the reading list and what was left out are gone.

## The suggestions

The strategy so far was one line: "We win by showing the one right thing." The person already had three domains in mind: the to-do and productivity space, behavioral psychology around lists and habits, and people's relationship with being busy and unfinished things.

AI narrowed the first one to "why busy people stop using to-do apps", because the whole space is too wide to learn much from. Then it suggested four more. Three of them:

- **Who should decide what comes first** (hospitals, and new research). Radiologists who changed the order of their queue were slower, but in a July 2026 experiment a ready-made order cut mistakes. **The edge:** know when to choose for someone.
- **Letting go of things well** (emerging research). A [2025 review of 235 studies](https://eprints.soton.ac.uk/506833/2/s41562-025-02312-4.pdf) linked giving up a goal with slightly less distress, and slightly less progress. **The edge:** help people drop things on purpose.
- **The work of noticing what needs doing** (an author, Allison Daminger). Her [interviews with 76 couples](https://dash.harvard.edu/server/api/core/bitstreams/0594bb9c-1c9d-4f31-bcde-00ad47bf3d7c/content) split the thinking work at home into noticing, finding options, deciding and following up. **The edge:** take on some of the noticing. A list starts after it.

It recommended the first one, because it tests the app's main bet, and asked which to include.

## The dive

`research/domain/who-decides-what-comes-first.md`

```markdown
# Who should decide what comes first

> A deep dive for the to-do app. Researched December 29, 2026. Sources checked by a separate AI, and what it found has been fixed. The Discovery, Design and Build lines are AI's ideas, not findings.

**Why this one:** Suggested by AI. The strategy is "we win by showing the one right thing", and this asks whether choosing for people helps them.

**Decisions it could change:** Whether we choose the first task or the person does. What we put first. Whether the rest of the list stays in reach.

## The short version

A set order can help people who find a task hard, and get in the way of people who don't. Hiding the rest of a queue made no clear difference in the one study here that tried it. So we suggest where to start, and keep everything else in reach. None of these studies looked at someone's own to-do list.

## 1. Hiding the rest of a queue didn't change speed or mistakes

- **What they found:** About 200 US online workers picked groceries in a set, first-come order. Those who saw only the current job did about as well as those who saw the whole queue ([Kagan, 2026](https://arxiv.org/pdf/2607.28820), preprint).
- **What most products do:** Two single-task apps, [Just One Task](https://apps.apple.com/us/app/just-one-task/id6444016119?l=ru) and [This One Thing](https://apps.apple.com/app/id6753627958), sell the hiding.
- **Discovery:** Ask people who quit a to-do app whether it was too many tasks, or not knowing which mattered.
- **Design:** One clear starting point, with the rest easy to reach.
- **The case against it:** It didn't measure stress or quitting. A [newer experiment](https://arxiv.org/pdf/2212.03931) found strong evidence that too many options put people off, in a task built to cause it.
- **Applies to us:** Yes. "The one right thing" is clearly first, with the rest in reach.

## 2. A set order helped people who found the task harder

- **What they found:** In the grocery task, an easiest-first order led to fewer mistakes than choosing your own (7.9% against 11.4%, firm only after adjusting for ability and job type). Weaker workers seemed to gain most. Among 87 high-school students in Bologna, a fixed order helped low scorers, and high scorers did best choosing freely ([Rattini, 2023](https://cris.unibo.it/retrieve/handle/11585/920485/185e6348-07d7-4e74-ad9b-6477978a3001/sceduling_vr_revision4.pdf)).
- **What most products do:** Help everyone the same way.
- **Discovery:** Ask people how they choose on good days and bad ones.
- **The case against it:** Doing the shortest tasks first was especially harmful for radiologists (finding 3). And low skill isn't a hard day.
- **Where the line is:** Never label someone as struggling, or take away their choice.
- **Applies to us:** Not yet. Talk to people first.

## 3. Choosing your own order can slow you down

- **What they found:** Radiologists at one company took 13% longer to read an image when they left the set order ([Harvard Business School summary](https://www.library.hbs.edu/working-knowledge/why-productivity-suffers-when-employees-are-allowed-to-schedule-their-own-tasks)). The cost shrank with experience ([Ibanez and others, 2018](https://ideas.repec.org/p/hbs/wpaper/16-051.html), abstract only). The grocery task found no reliable slowdown.
- **What most products do:** Leave the sorting to the person. Todoist suggests [marking your own top three](https://www.todoist.com/help/articles/plan-your-day-with-the-todoist-today-view-UVUXaiSs).
- **Discovery:** Watch someone start their day, and time how long until the first real task.
- **Design:** Open with a suggestion already made, which people can change.
- **The case against it:** 187 US employees felt more engaged on days they planned, though that faded with heavy interruptions, and it can't show cause ([Parke and others, 2018](https://lbsresearch.london.edu/id/eprint/894/1/Parke%20et%20al.%20(JAP).pdf)).
- **Applies to us:** Yes, in part. Suggest where to start, and let people change it.

## Where the experts disagree

**Is choosing your own order a cost or a benefit?** The radiology study found a cost. The planning study links it with a better day. We suggest, and the person settles it.

**Is easiest-first a good order?** It cut mistakes in the grocery task and slowed the radiologists. So we shouldn't put the easy task first by default.
```

## The summary

`research/domain.md`

```markdown
# What we know about our field

> The to-do app. Updated December 29, 2026. Each line links to the dive it came from.

## What applies to us

- **Hiding the rest of a queue didn't change speed or mistakes.** The one right thing is clearly first, and the rest stays within reach. ([Who decides what comes first](domain/who-decides-what-comes-first.md))
- **Choosing your own order can slow you down.** We suggest where to start, and people can change it. ([Who decides what comes first](domain/who-decides-what-comes-first.md))

## Domains

| Domain | Suggested by | Status |
| --- | --- | --- |
| [Who should decide what comes first](domain/who-decides-what-comes-first.md) | AI | done, December 29, 2026 |
| Why busy people stop using to-do apps | you, narrowed by AI | next |
| Being busy and unfinished things | you | not decided |
| Letting go of things well | AI | not decided |
| Behavioral psychology around lists and habits | you | not decided |
| The work of noticing what needs doing | AI | not decided |
```

## Why it's useful

"Showing the one right thing" could have meant an app that hides everything but one task. The dive moved the effort from hiding the list to choosing well, and it warned against the obvious default of putting the easiest task first.

The first draft also claimed that due dates pull people away from what matters. The separate checker opened the study and found it had tested made-up urgency, not real due dates. That's why the check is there.
