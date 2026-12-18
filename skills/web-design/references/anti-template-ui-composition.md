---
name: anti-template-ui-composition
description: Use when a UI looks templated or card-heavy. Reshape it.
version: 1.0.0
author: asepharyana
license: MIT
metadata:
  hermes:
    tags:
      - frontend
      - design
      - layout
      - data-viz
      - composition
    related_skills:
      - frontend-design-direction
      - design-system-migration
      - design-system-authoring
---

# Escaping the card grid

Any UI can be made to *work*. The failure mode that follows is that it works the
same way everything else works: a grid of equal rounded rectangles, each with a
title bar, each containing a bar chart. That is not a design — it is a default.

This skill is the structural method for getting out of it. It is stack-agnostic:
plain CSS custom properties, with notes for Tailwind. Nothing here depends on a
particular component library or brand.

## When to Use

- Building a dashboard, console, analytics surface, admin panel, or any screen
  whose job is to answer questions about data.
- The user says the UI looks "monotonous", "generic", "like a template",
  "boring", "sama seperti biasa", or asks for something "kreatif".
- Redesigning an existing surface where every panel is a card and every panel is
  a bar chart.
- You are about to render a data set and the only form you can think of is a
  ranked bar list. Stop and use the form table below.

Do NOT use this for marketing pages, editorial sites, or games — those want a
different kind of expressiveness. This is for tools people read repeatedly.

## Routing table

| ask / when | load |
|---|---|
| Does this UI read as a template? Seven symptoms, the pre-edit self-check | `references/anti-template-ui-composition/diagnosis-and-selfcheck.md` |
| Choosing the form from the question (short table; full library in `references/anti-template-ui-composition/form-selection.md`) | `references/anti-template-ui-composition/form-by-question.md` |
| Poster type scale, rules instead of containers, one accent, colour semantics | `references/anti-template-ui-composition/type-rules-accent-colour.md` |
| Data-driven geometry, charts that don't lie, motion, sharp corners | `references/anti-template-ui-composition/data-charts-motion.md` |
| The fixed ground layer and the anti-pattern list | `references/anti-template-ui-composition/ground-antipatterns.md` |
| Pre-ship checklist, adapting to Tailwind/plain CSS/CSS-in-JS, worked example | `references/anti-template-ui-composition/checklist-stacks-example.md` |
| Full form library with markup sketches and when each form is wrong | `references/anti-template-ui-composition/form-selection.md` |
| Copy-paste CSS: token layer, poster type, rules, dividers, ground | `references/anti-template-ui-composition/type-and-rules-css.md` |

## Always apply

- The method is structural, not chromatic. Retinting tokens, changing the accent
  or adding a gradient does not fix a template.
- Name the page's primary block and make it answer first, at poster scale.
- Form follows the question, never the components you happen to have.
- One accent, with a job. Colour states facts and never decorates; absence is
  never a colour.
- No decorative motion; reduced motion renders the final state.
