# Five structural alternatives

Start only once REFERENCES is approved, on its own or under the yes to the design spec. Create exactly five alternatives by default. A user can
explicitly request a different count, but the supplied renderer and review validator intentionally
support the five-option default; use another artifact method for an agreed different count.

## Make the divergence substantive

The five can differ in how they work, not only in where things sit. What's on the screen first, what
takes a tap, what the product does by itself and how someone answers are all open, as long as each
option still does every essential.

- **If they compared flows,** all five follow the one they chose.
- **If they didn't,** make one or two of the five work in a way the others don't, when you have an idea you'd defend.
  It can use different screens or steps. Start its description with "Works differently:" and say how,
  so nobody takes it for a new arrangement. If they like it, change the design spec with their yes.

Keep outcome, essential requirements, fixture data and primary scenario comparable. Vary the
organizing principle, grouping, hierarchy, disclosure, primary action location or task emphasis.
Show the tradeoff each structure introduces. No alternative may look cleaner by omitting a
required capability. No Option One is obliged to preserve a starting wire, even if one exists.

Build a compact divergence matrix before drawing. Two options must differ in meaningful
structure or task support, not just order/color/rounded corners. When the evidence supports fewer
sensible structures, explain the issue rather than inventing five superficially distinct skins;
ask the user before changing the agreed count.

## Shared prioritized brief — five answers to one problem

Use the approved [directions](../templates/directions.md) as the comparison contract:
- **Must solve:** essential task/content/action requirements with stable IDs. All five support
  the same set. Distinguish confirmed requirements from assumptions the user agreed to explore.
- **May vary:** organizing principle, grouping, ordering, emphasis, disclosure and action placement.
  List the ideas and reference decisions that motivate those differences.
- **Deferred:** secondary capabilities, detailed states and visual styling not needed to select
  the structure. Deferred items do not silently appear as differentiating features in one option.

Keep the same fixture data, viewport and representative scenario. Before showing the wires,
check each essential against each option and name the section/action path that supports it.
Progressive disclosure can satisfy an essential through an explicit reachable path, not by
simply claiming it is covered. Do not compare a complete option against one missing a task.

When one option reveals a genuinely valuable new requirement, pause to propose it. The user
may approve adding it to the shared brief (then update all options), defer it, or explicitly
approve an asymmetric experiment and its comparison limits. Do not silently change scope.
Do not reopen BRIEF for a wording refinement, but material new tasks/outcomes require that gate.

The renderer's `essential_requirements` and every concept's `covers` list must match the
approved shared essentials exactly. The validator checks declarations, NOT whether a drawing
actually supports a task. Review the real drawings against the named section/path matrix. Keep that
matrix available but do not demand the user score or fill it out.

## Fidelity and presentation

Draw the five as **detailed black and white screens**, side by side. Each should look like a real app
someone could be holding, with everything but the brand, so people can feel how the ideas differ.

- **Real words everywhere:** headings, buttons and true-to-life content. No gray lines standing in for
  text, and no Lorem ipsum.
- **Real parts:** buttons, fields, list rows, cards, sheets, tab bars, simple line icons, and initials for
  people. One main button in solid black.
- **Black, white and gray only.** No color, brand, photos or illustrations. Those belong to visual
  design. If a photo matters to the idea, leave a gray space with an icon.
- **One shared style.** All five use the same type, parts and finish, and the same people, dates and
  items. Only the idea should differ, because people fall for whichever looks most finished. Don't
  restyle a part to help one option. Option Six uses the same style.
- **Draw every essential.** If one is a tap away, list it under the drawing as not on this screen.
- **Don't invent features.** A believable detail is fine. A new thing the product does isn't, unless
  all five have it or you say so.

They're pictures, not something to click. Look at the page yourself before showing it: no cut-off
words, nothing overlapping, and no screen that only works because the content is short. If a screen
runs long, let it. That's worth seeing.

Use the included [screen maker](../assets/wires/USAGE.md): write what goes inside each phone in simple
HTML with its shared parts, and it makes the page. Figma frames (with write permission) or another
drawing tool are fine too, at the same level of detail. If someone wants a quicker, rougher look,
redraw all five, never only one. None of this is permission to write application code.

## Critical states only

Default: ONE shared representative state with the same fixture data across all five options.
Pick the scenario that exposes the important structural tradeoff. A mixed example (healthy
connections plus one issue) may suffice; do not always begin with pristine empty screens.

Ask of each companion: "Could this change which structure the designer chooses?" Add one
only if yes and record why. Usually zero or one companion is enough; at most two per option
without explicit expansion approval. No all-states requirement. Additional states are shown
only as separate labeled wires when relevant, not a toolbar or a permutation generator.
Keep deferred states in a short backlog. At task review, add a state only when needed to check
a task. Broader coverage belongs to the approved design/handoff, not each of the five concepts.

## Names that survive dictation

Use stable numbers plus short titles, e.g. "Option Two — Attention First." Define a small
section registry of short, distinct names such as Overview, Connection Health, Accounts,
Link Account, Management Details. Same purpose → same name across concepts. Different
composition → different layout, not a new synonym. A unique section may have a unique name.
Do not force identical sections, duplicate content or a particular information architecture.

Put review labels outside or immediately above the boxes as annotations; distinguish them
from customer-facing copy. Repeat a section name with an instance qualifier where necessary,
such as "Accounts / Cedar Bank." Never silently rename a section mid-review. Keep internal
IDs for traceability; the user need only say the name and option number.

## Show, then stop

Present a five-option overview with names, ideas and one tradeoff each. Say in a few lines
what you learned, what shaped each option, and that choosing these five was your call. Invite an
orientation pass, then focus Option One. Use the open-ended prompt from
[dictation review](dictation-review.md) and stop. No selection UI, no requirement to fill a
feedback form. Preserve the viewed option revision throughout the narrated reviews.
