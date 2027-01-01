# Translating one-to-one

A translation answers one question: what would this screen look like if our team had built the same idea? It is a comparison tool, not a proposal.

## Read the design system first

Inspect the real source and note the color, type, spacing and shape tokens, available components and their states, layout and navigation conventions, and content style. Reuse actual tokens and components when the code is available. If the source is only a few screens, list what you inferred.

## What stays and what changes

| Keep from the source | Replace with the user's system |
| --- | --- |
| Information order and priority | Color, type, spacing and shape |
| Grouping and relationships | Components and icons |
| Amount of content on screen | Navigation shell and platform conventions |
| Interaction model and disclosure | Wording, in the user's content style |
| Position and prominence of actions | Names, data, imagery and branding |

Use one shared set of fictional data across all translations in a feature area, so differences come from the design and not the content.

## Resist improving

If the source has a confusing hierarchy, keep it and note it. Fixing problems here hides the comparison and mixes translation with remixing. Two exceptions:

- Meet the design system's basic accessibility standards, such as contrast and touch target size.
- Leave out deceptive or harmful patterns, and explain the omission.

Log both as deviations.

## When the system has no match

Do not quietly invent a component. Choose the closest existing one, or build a clearly labeled placeholder from existing tokens. Add it to the gaps list with where it appeared and why it matters. Gaps that recur across strong screens are useful input for the design system team.

## Check before presenting

- Source and translation have the same structure when viewed side by side.
- No competitor name, logo, artwork or distinctive copy remains.
- All translations share the same system, screen size and data.
- Every substitution, deviation and gap is logged.
- Pages open and display properly at the target size.
