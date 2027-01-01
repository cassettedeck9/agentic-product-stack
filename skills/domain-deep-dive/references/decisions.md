# Keeping decisions and files in step

One file, `decisions.md`, in the product's folder beside `foundations.md`. It covers the product and all its features. It's the first place to look when two files disagree.

## What goes in

A decision belongs here if it would still be true after the screen was redrawn. "Not this one lasts until tomorrow" does. "The button is black" doesn't, so it stays with the design.

Record a decision when the person makes it, in the same turn if you can save files. Don't leave it for the end, and don't ask them to carry it to another chat. A clear statement is enough. If you can't tell whether they decided or were thinking aloud, ask. Your own suggestions stay `PROPOSED CHOICE` until they say yes. In conversation, say the decision in plain words. IDs are for the files.

## The file

```markdown
# Decisions: {product}

## In force

| ID | Decision | Applies to | Status | Who, when | Why | Turned down | Replaces |
|---|---|---|---|---|---|---|---|
| STR-12 | {the whole rule, in one or two sentences} | {Whole product, or the feature's name} | APPROVED CHOICE | {name}, {YYYY-MM-DD} | {the reason, in their words if you have them} | {what they said no to} | STR-06, STR-11 |

## Replaced

| ID | What it said | Replaced by | When |
|---|---|---|---|
| STR-11 | {the old rule} | STR-12 | {YYYY-MM-DD} |

## Files to update

- [ ] [{file}]({relative link}): says "{the old words}". Should follow STR-12.
```

Number decisions in one series, whichever skill adds them. Keep IDs that already exist, and never reuse one. If the file already has another layout, keep its rows and add the missing headings.

## When a decision changes

1. **Write the new one.** Add a row with the whole rule, so nobody has to combine two rows to know what's true.
2. **Retire the old ones.** Move every row it changes to Replaced, even if only part of the row changed. If part of an old row still holds, put that part in the new row.
3. **Find what disagrees.** Look through the product's folder and any design files for the old rule: its ID, its words, and the same idea said another way. Read the files that depend on it. A search alone misses rewordings. Look for lines that call it undecided, too.
4. **Show one list and ask once.** Give each file one short line, with what's out of date, then ask, "Shall I update these?" The full detail goes under Files to update, not in the message.
5. **With a yes, change only those lines.** Leave the rest of the file alone, and give the changed line the new decision's status and ID.
6. **List what's left under Files to update.** That's anything they said not yet to, any picture or design that has to be redrawn, and any line that needs a new choice first. Name the skill that would fix it. Tick a line only when the file is right.

Never rewrite what happened: sources, findings, quotes and dated notes stay as they were. Change what a file says the product does, not what somebody said or found.

If a file is out of date for another reason, such as newer research, list it under Files to update too. When you start work, read that list, and don't rely on a line that's on it.

## Keep the start page true

The project's `INDEX.md` is what every builder's AI reads first. If it has "Rules in force", it's a start page, and a rule missing from it is a rule builders will break. Update it in the same turn, without asking again, because it only repeats what the person already decided:

- **A new or changed decision:** put the rule under Rules in force with its number, and take out the ones it replaced. If it was listed as not decided, remove it from there.
- **Something proposed or still open:** add it under "Not decided, so ask", never as a rule.
- **A change to page one of `foundations.md`, the roadmap or the current design:** change the matching line, including the status.
- **A new file others will need:** add it to Where to look. **A file that's now wrong:** list it under Out of date until it's fixed.

Change the date, and keep the page to about 500 words. In your reply, say in a few words that you updated it. If there's no start page, carry on. Product Foundations makes it.
