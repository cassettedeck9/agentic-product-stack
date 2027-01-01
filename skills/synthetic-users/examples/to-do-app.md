# Example: a to-do app

The app, the people and the interviews are made up, to show the size to aim for. Nobody was interviewed.

## What it had to work with

`foundations.md`, in short: a to-do app for people who are already busy. It wins by showing the one right thing to start with. The team also wrote a customer story, with the line "I keep the real list on paper". Nobody said it. It's the team's own line.

## Who's in the group

> **AI:** I'd start with three. They split right after adding a task.
>
> - **Nadia** types it, leaves and doesn't look back. She matters most, because your strategy is about busy people.
> - **Ines** goes back to check that it's there, on the right day.
> - **Walt** is happy with his paper list, and has no reason to switch.
>
> Does one of them sound wrong, or is someone missing?
>
> **You:** Those work. We had people leave because setup took too long.
>
> **AI:** Then I'll keep that out of their files and see if Nadia predicts it.

## `walt.md`

```markdown
# Walt: happy with his paper list

**Synthetic user.** Not a real person. Status: approved by the product owner on December 29, 2026

| | | Where it came from |
| --- | --- | --- |
| **Wants to** | See everything for tomorrow in one place | |
| **Does today** | Writes tomorrow's list on paper each evening | the team's story |
| **Looks for help when** | Rarely. Someone told him to try it | |
| **Would say** | "Put it on tomorrow's list", "cross it off" | |
| **Decides by** | Comparing each step with writing one line on paper | |
| **Worries that** | He'll lose sight of the whole list | the team's story |
| **Gives up when** | It takes longer than paper | |
| **Would never** | Keep two lists going | |
| **Switches only if** | He can see all of tomorrow at a glance, three evenings in a row | |

**Checked against something real:** not checked. There was no fact about people who stay with paper.

**Ask a real person like this:** "Show me the last list you made. What happened to the things you didn't finish?"

## Change log

Only something real changes this file. A synthetic run never does.

- December 29, 2026: Created from foundations.md and the team's customer story.
```

## One problem from a run

The task was "You need to call the vet tomorrow, and you want to be sure you won't forget." Ines did it in a "doesn't trust you" situation.

```markdown
### Tomorrow's task doesn't show up where you left it

- **Seen:** The screen says "Saved" and goes back to Today, and the task isn't there. It's under Park.
- **Repeat it:** Press +, type "Call the vet", pick Flow, choose "Tomorrow morning", press Save.
- **Who hit it:** Ines, who doesn't trust the app today
- **Reaction:** She thought it was lost.
- **What it cost:** Left her with something wrong
- **Picture:** ines-6-saved.png
```

And the question it led to: "Tell me about the last thing you had to remember for the next day. What did you do with it?"

## When you hear from real customers

> **You:** We did four interviews. One person uses paper for today and a phone for anything with a time. And Walt deleted a task by accident in the last run, so make him clumsy.
>
> **AI:** The interview narrows one of Walt's lines. "Keep two lists going" becomes "Keep the same list in two places". One person isn't enough to change more.
>
> I'd leave out clumsy. That came from our own run, so it says nothing about real people. The two buttons nearly touch, so I'd look at the screen first.
