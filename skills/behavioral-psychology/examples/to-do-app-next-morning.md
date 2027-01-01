# Worked example: a to-do app, the next morning

This one works at the level of one step. The app is made up, and so are the person's answers. The effects and their sources are real.

## What they asked

> People add a few tasks on day one, then never open our to-do app again. Here's the screen they see on day two.

The screen opens on the whole list. Yesterday's three unfinished tasks are at the top, in red, marked "Overdue".

## What's stopping them

"We want people to open the app in the morning and leave knowing what to do first. What I think stops them is that the first thing they see is what they didn't do. There's also no moment in the day that brings them back. Is that what's stopping them?"

> Yes, the red is what people complain about.

## The line

"Should the app remind people every morning, or only on mornings when they've picked a task the night before? I'd go with only when they've picked one, because then the reminder is something they asked for."

> Only when they picked one. I hate apps that nag.

## What it saved

```markdown
# Daily list: opening the app on day two

Updated December 29, 2026. Looked at: a screenshot of the day-two screen

- **Level:** one step
- **What we want:** People open the app in the morning, and leave knowing what to do first.
- **What's stopping them:** "It just shows me what I didn't do." (customer complaints about the red)
- **What's stopping them:** "I forgot about it."

## Checks

### Fresh start

- **Why it fits:** A new morning is a natural beginning, and the screen treats it as a continuation of yesterday.
- **Source:** [Dai, Milkman and Riis, 2014](https://econpapers.repec.org/RePEc:inm:ormnsc:v:60:y:2014:i:10:p:2563-2582)
- [ ] Nothing left over from yesterday is on the first screen until you ask for it.
- **Today:** Fails. Three red tasks are at the top.
- **It's a trick when:** Old tasks disappear and nobody says where they went.

### If-then plans

- **Why it fits:** People who decide when they'll do something are more likely to do it, so the evening is the time to ask.
- **Source:** [Gollwitzer and Sheeran, 2006](https://kops.uni-konstanz.de/entities/publication/2e749bfb-8533-437c-8203-7e788c910c5f)
- [ ] You can pick tomorrow's first task, and when you'll do it, before you close the app.
- **Today:** Fails. There's no way to plan the next day.
- **It's a trick when:** The plan turns into a reason to message people about other things.

## Where we draw the line

Lines from the level above: none

- One reminder, and only when someone picked a task: "I hate apps that nag." (the product lead, December 29, 2026)

## Changes

1. Open on one line, "What's first today?", with the task they picked last night under it. (Fresh start)
2. Put unfinished tasks behind "3 from yesterday". Take out the red and the word "Overdue". (Fresh start)
3. When someone ticks their last task or opens the app after 6 PM, ask "What's first tomorrow?" with a time beside it. Closing it is one tap. (If-then plans)
4. Send one reminder at the time they picked, with the task in it: "Call Mom. You said 9:00." (If-then plans, and the line above)

- **Picture:** out of date. The day-two screenshot still shows three red tasks and "Overdue". It's from the live app, so the new screen has to be drawn.

## How we'll know

- **It helped if:** More people who add a task on day one tick something on day two.
- **It's too pushy if:** People turn reminders off, or stop picking a task at night.
```

## The same question, at the other levels

The answer changes with the level, even for one effect. Here's If-then plans, and what stands in for it higher up.

| Level | What's stopping people | Check |
| --- | --- | --- |
| **One step** | The day-two screen shows what they didn't do. | You can pick tomorrow's first task, and when you'll do it, before you close the app. |
| **Feature:** planning a day | They can write tasks down, but not decide when. | Any task can have a time, and tomorrow is as easy to plan as today. (If-then plans) |
| **Product** | A list only helps people who already know where to start. | You leave each visit knowing the next thing to do. (Present bias) |

At the product level it stops there, and says what that principle would mean for the strategy. It doesn't design a screen.

## What it left out

- **Loss aversion.** A streak would bring some people back, but the complaint is already about feeling behind.
- **Rewards.** Points don't answer either reason, and they can make people less interested in the thing itself.
