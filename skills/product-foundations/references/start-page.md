# The start page

`docs/product-wiki/INDEX.md` is the one page every builder's AI reads before it plans, designs, writes or builds. It says what's true now and where to find the rest. People can read it too, in about two minutes.

## Create it

Do this when you first save a `foundations.md`, even a rough vision. Use [the template](../templates/start-page.md).

- **Say how settled it is.** The first line under the title gives the status. While `foundations.md` says `ROUGH VISION` or `DRAFT FOR REVIEW`, the page says "Draft". After a yes it says "Approved by [name], [date]".
- **Before a strategy is chosen,** write "Not chosen yet" under How we win. Don't describe the options there. Under Where to look, link `research/strategies.md` if it exists, and say none of them is agreed.
- **Leave out what you don't have.** Delete an empty table. Never fill one with a guess.
- **If `INDEX.md` already exists,** keep what's in it. Add the missing parts around it, and move its links into Where to look or the feature table. Show the person before you replace any of their own words.

## Choose what goes on it

- **Every approved decision that could change what someone builds.** In our own test, a builder broke the one rule that had been left off the page. If there isn't room to spell one out, name it on the "Also in force" line with its number.
- **Only approved decisions are rules.** Something proposed goes under "Not decided, so ask". So does anything the person hasn't settled that a builder could trip over.
- **The rule itself, not the story behind it.** The reason stays in `decisions.md`.
- **About 500 words.** Past 700, shorten the wording first. Never drop a rule to save space.

## Keep it true

[Keeping decisions and files in step](decisions.md) says how to update it when something changes. `decisions.md` is right when the two disagree.

If you can run Python, check the page after you change it, from this skill's folder:

```text
python3 scripts/check_start_page.py <path to INDEX.md>
```

It finds approved decisions that aren't on the page, replaced or proposed ones shown as rules, a status that doesn't match `foundations.md`, broken links and a page that's too long. It can't tell if the words are right, so read the page yourself too.

## Point every AI to it

Once the page is saved, offer to add this line to the project's `CLAUDE.md` or `AGENTS.md`, the files AI coding tools read first. Add it only with a yes, and only once:

```text
Before you plan, design, write or build anything for this product, read `docs/product-wiki/INDEX.md`. It has the strategy, the rules in force and where to find the rest. If a request breaks a rule, say so before you build.
```

## More than one product

Give each product its own start page at `products/<product>/INDEX.md`, with links that work from there. The top `INDEX.md` then holds what the products share and one line on each: its name, what it's for, its status and a link to its page.
