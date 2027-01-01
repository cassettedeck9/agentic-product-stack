# Example: a to-do app

A made-up product for working parents, and a made-up person, Sam, who owns it. The roadmap has two problems under Now: not knowing where to begin, and being chased by people who are waiting.

## How the talk changed the page

Sam's files had already settled who it's for, that it's only for the phone, that there's no tour and that there's no settings page. So none of that was asked.

| What came up | What Sam said | What moved |
| --- | --- | --- |
| If people pay, paying is an experience, and it's missing | "I don't know yet" | It went under Still open |
| The first morning could be part of The morning | "No, that's where we'd lose them" | Nothing |
| "Done" says so and stops, so where does telling someone begin? | "Offer it in one line. Don't push it" | The edge between The morning and Let people know |
| Where to be the best: The morning and Let people know | "Those two" | Both are in yellow |
| Nothing led to the account, and you could only tell someone after finishing | "From the whole list, for both" | Two new ways in |
| Let people know takes on a problem under Now, so build it fourth | "The list first. They won't trust the one thing if they can't see the rest" | The list is fourth, and Let people know is fifth |

Each row was one message. The fourth row was a choice only Sam could make. In the last one, Sam had a good reason to go against the recommendation, so the order changed.

## The finished file

```markdown
# To-do app: core experiences

- Promise: You start the day knowing where to begin, and the people counting on you aren't left waiting
- Status: Approved by Sam, 2027-01-01
- Screens: Phone

## The experiences

### The first morning
- Kind: Getting started
- Job: Get one useful answer before asking for anything
- Care: Keep it simple
- Order: 3
- Begins: They open the app for the first time
- Ends: They have one thing to do, and they know why
- Problem: "I look at everything I have to do, and I can't tell where to begin."
- Covers: Typing a couple of things on their mind, and getting one back with a reason. No tour
- Leads to: The morning
- Screen 1, Somewhere to type: field, field, button, keys
- Screen 2, First answer: card, text, button

### Add something
- Kind: Feature
- Job: Get it out of their head in seconds
- Care: Keep it simple
- Order: 2
- Begins: They remember something, at any time of day
- Ends: It's saved, and the phone is down
- Problem: "Staying organized turns into one more job, so I give it up."
- Covers: Typing a few words, and fixing a mistake. It never answers with a question
- Leads to: The morning, The whole list
- Screen 1, A blank line: field, button, keys
- Screen 2, Saved: gap, tick, text

### The morning
- Kind: Home
- Job: Show one thing to start with, and why
- Care: Be the best at this
- Order: 1
- Begins: They open the app early, in the kitchen
- Ends: They've put the phone down to go and do it. Coming back to say it's done ends it too
- Problem: "I look at everything I have to do, and I can't tell where to begin."
- Covers: The one thing and its reason, "not now", done, and a morning when nothing looks pressing
- Leads to: Let people know, The whole list, Add something
- Story map: features/the-morning/story-map.html
- Screen 1, One thing, and why: card, text, button, second
- Screen 2, "Not now" shows the next: card, text, button, second
- Screen 3, or Done: gap, tick, text, second
- Screen 4, or Nothing looks pressing: gap, title, text, second

### Let people know
- Kind: Feature
- Job: Tell whoever's waiting before they ask twice
- Care: Be the best at this
- Order: 5
- Begins: Something somebody was waiting for is done, or it's going to be late
- Ends: They know, in the person's own words
- Problem: "Somebody needed something from me, and they had to chase me for it."
- Covers: A message ready to send, changing the words, and saying it'll be late. After "Done" it's offered in one line, and never sent for them
- Why it stays separate: People should be able to tell someone it'll be late without finishing anything
- Leads to: The morning
- Screen 1, A message, ready: title, card, button, second
- Screen 2, Sent: gap, tick, text

### The whole list
- Kind: Feature
- Job: See everything, when they want to
- Care: Keep it simple
- Order: 4
- Begins: They want to check, find or change something
- Ends: They found it, or they trust nothing's missing
- Problem: "I go around with all of it in my head, in case I've forgotten something."
- Covers: Everything they've added, ticking things off, and changing the words
- Leads to: Add something, Let people know, Their account
- Screen 1, Everything: row, row, row, row, row, row
- Screen 2, Change the words: field, button, keys

### Their account
- Kind: Running it
- Job: Keep their things safe, and let them leave with them
- Care: Keep it simple
- Order: 6
- Begins: They want to sign in on a new phone, or to leave
- Ends: Their things are where they want them
- Problem: None on the roadmap. Every app that keeps people's things needs it
- Covers: Signing in, privacy, taking their things out, and closing the account. No settings page
- Leads to: The morning
- Screen 1, Account: title, row, row, row
- Screen 2, or Leave with their things: title, text, button, second

## Still open

- How will it make money? If people pay, paying is an experience too
```
