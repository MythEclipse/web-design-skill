# Checklist, stack adaptation, worked example

## Checklist before calling it done

- [ ] The page answers one question in the first viewport, at poster scale.
- [ ] Exactly one number is at mega size; the secondary figure is outlined.
- [ ] Every panel's form matches its question (run the form table over it).
- [ ] Sections are divided by rules and a margin column, not by boxes.
- [ ] The accent appears only where it carries a job.
- [ ] Absence is hatched/outlined, never coloured as good.
- [ ] No status meaning is carried by colour alone.
- [ ] Every dynamic size arrives as a custom property, not an inline dimension.
- [ ] Charts: one lane per series, scale labelled, zero series removed.
- [ ] Reduced motion renders the final state.
- [ ] Touch targets on the controls a thumb lands on are at least 44px.
- [ ] Swap the labels: does it still look like a different product? If it looks
      identical, you have a template.

## Adapting to any stack

The method is CSS-native and portable:

- **Tailwind**: put the custom classes in one `@layer components` block (or a
  `components.css`) and reference them by name; keep the tokens in `:root` /
  `.dark` and alias them through `@theme inline` so dark mode resolves at
  runtime. Do not assemble new colour or spacing in the JSX — a design lint that
  forbids raw values and arbitrary values will (correctly) reject it, and the
  next person will not find the decision.
- **Plain CSS**: the same, minus the theme bridge.
- **CSS-in-JS**: keep the token layer as custom properties on `:root` anyway, so
  the design survives a change of runtime.
- **Anything else**: if you cannot express the poster scale, the rules and the
  ground as custom properties, the constraint is in the tooling, not the design.

See `references/anti-template-ui-composition/type-and-rules-css.md` for the concrete recipes.

## Worked example

A live moderation console shipped with an eight-tile KPI strip over a table, and
every panel below it was a ranked bar list. The redesign that worked did three
things, in this order:

1. **Named the primary block**: "is moderation happening, and how much" — and
made it one poster number plus one outlined secondary, instead of eight tiles.
2. **Re-formed two panels by question**: verdict mix became one stacked bar
   (it is a proportion, not a ranking), and queue health became stations on a
   path (they are positions, not competing categories).
3. **Removed every box**: sections became a 2px rule plus a margin column, and
the readout grid got its dividers from a 1px gap.

No new dependency, no new colour language beyond one earned accent. The lesson
transfers: the paint was never the problem.
