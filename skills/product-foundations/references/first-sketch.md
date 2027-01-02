# The first sketch

A quick drawing of the whole product, made from the strategy alone. It gives people something to react to while the strategy is still easy to change. Some of it will be wrong, and that's fine.

## When to draw it

- **After the full draft, before you ask for the yes.** A rough vision is too early, because the strategy hasn't been chosen.
- **For a product, not a feature.** If the product already exists, draw what the strategy would change it into.
- **If there's a `core-experiences.md`,** don't draw one. The product has been worked out further than this already.
- **If they say they don't want one,** go straight to the yes.

## Draw it

Draw from `foundations.md` and `decisions.md`. Don't ask anything for it, and don't do research for it. Where the strategy says nothing, use your best guess and say it's one.

1. List the product's main experiences, usually four to seven, in the order someone meets them: getting started, the normal day, each main job, and what every product needs, such as an account. Nothing on it may break a decision in force.
2. Give each one to four screens, with the words written out: what people read first, what they type and what they tap. Use one everyday example all the way through. Keep it plain and in black and white.
3. Mark the one to three that carry the bet as "Be the best at this". That's your suggestion.
4. Under "Still open", list up to three things you had to guess that could change the strategy.

Look for the Core Experiences skill beside this one, in `../core-experiences/`. If it's there, fill in its `templates/core-experiences.md` as the template's note on a first sketch says, save it as `first-sketch.md` beside `foundations.md`, and make the page from that skill's folder:

```bash
python3 scripts/experience_page.py <path to first-sketch.md>
```

Use only its template and its script. Its conversation comes later. If the skill isn't there, or you can't run Python or save files, give the sketch as a table in the chat: the experience, its screens, and the words on each.

## Show it

Put it in the same message as the bets, above the question. Show a picture or the page, and say three things in a line each:

- It's a first sketch from the strategy alone, and nobody has approved it.
- The part that shows the bet best.
- The biggest thing you had to guess.

**If something on it looks wrong to them,** find out if the strategy is wrong or only the drawing. If it's the strategy, fix that first, then redraw. If it's the drawing, fix it in a line and move on. Don't polish it.

## Afterwards

- Don't put it in `INDEX.md` or `decisions.md`, and don't design or build from it. It settles nothing.
- After the roadmap and the inspiration board, Core Experiences redraws it and says what changed.
