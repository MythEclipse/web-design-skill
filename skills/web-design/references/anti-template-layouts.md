---
name: anti-template-layouts
description: "Escape card grids with data-driven UI forms, poster typography, rules over containers, and honest charts."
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

The **dashboard form-selection rules** below target data-heavy tools and consoles; the **Complex Spatial Composition Primitives** further down apply across all full-bleed websites (marketing, editorial, portfolios, and apps).

## Always apply

- The method is structural, not chromatic. Retinting tokens, changing the accent
  or adding a gradient does not fix a template.
- Name the page's primary block and make it answer first, at poster scale.
- Form follows the question, never the components you happen to have.
- One accent, with a job. Colour states facts and never decorates; absence is
  never a colour.
- Purposeful stateful motion only (no gratuitous loops); reduced motion renders the final state.

## Deep Copy-Paste Catalogs

| catalog | load |
|---|---|
| Full form library with markup sketches and when each form is wrong | [form-selection.md](references/anti-template-layouts/form-selection.md) |
| Copy-paste CSS: token layer, poster type, rules, dividers, ground | [type-and-rules-css.md](references/anti-template-layouts/type-and-rules-css.md) |

---

# Diagnosis: spotting a template

## The diagnosis: seven symptoms of a template

1. Every surface is the same rounded rectangle with a title bar.
2. The biggest number on the page is ~28px. Nothing answers first, so the eye
   has no entry point and reads the page in DOM order.
3. The page opens with 4–8 equal tiles. Equal weight is a page that makes no
   statement.
4. Every panel is a horizontal bar chart. Ranking is the only form in the
   vocabulary, so every different question gets flattened into "which is
   biggest".
5. Empty, loading and error states are cards too — a smaller card inside a
   bigger one.
6. Spacing is uniform: the same padding inside every box. Structure comes from
   borders instead of from rhythm, so removing the borders would leave nothing.
7. You could swap the labels and it would still be a plausible dashboard for an
   unrelated product.

**Three or more true means the problem is structural, not chromatic.** Retinting
the tokens, changing the accent colour, or adding a gradient does not move any of
these seven. That is the most common way a redesign ships and still looks like
the old thing.

## The self-check before the first edit

Name the page's **primary block** — the one thing a reader must be able to answer
from a glance. Then ask: after this redesign, is the primary block still the
component that was there before?

If it is still "a KPI strip over a data table", the structure did not move, no
matter how the palette looks. Fix the primary block first; the tokens are
incidental and can ship alongside.

---

# Pick the form from the question

## Pick the form from the question, not from the components you have

This is the whole method. Before choosing a component, write the question the
surface answers as a sentence. Then match it:

| The question | The form | Not this |
|---|---|---|
| "What share of the whole is each part?" | **One** stacked bar, segments sized by share | N rows ranked against each other |
| "Where does work pile up / what stage is it at?" | Stations on a path, hollow at zero, filled when occupied | A ranked list of stages |
| "Which one is biggest?" | Ranked ledger: the bar is the row's own background | Thin progress line floating under text |
| "How does it change over time?" | Columns or an area, one lane per series | Two series on one plot with two axes |
| "How far along a 0..1 scale, against a threshold?" | Gauge with a tick at the threshold | A percentage in a card |
| "When during the day?" | Dial or heat strip, 24 fixed slots | A ranked list of hours |
| "What happened, in order?" | A wire: a line with nodes, time in the gutter | A card per event |
| "One fact about the whole page?" | A poster-scale number, set 5–10× everything else | One of eight equal tiles |
| "Two figures, and which one matters?" | Filled number + outline-only number beside it | Two equal tiles |
| "Nothing has happened yet." | A ruled strip with one sentence | An empty card, or a chart of zeros |

The test for any new panel: **can you state its question as "which is
biggest"?** If not, a ranked bar list is doing violence to the data, and the
reader will feel it even if they cannot name it.

Full table with markup sketches and the cases where each form is wrong:
`references/anti-template-layouts/form-selection.md`.

---

# Type, rules, accent, colour

## Type is the layout

When the boxes go, type has to carry the structure. That means a scale with real
jumps, not 14/16/18/20/24.

- **One number at poster scale per page.** Set the number the page is *about* at
  5–10× the surrounding text — a clamp like
  `clamp(4.25rem, 2.2rem + 9.5vw, 10.5rem)`. A dashboard whose largest number is
  28px has no hierarchy at all.
- **A second figure, outlined.** The figure behind the first is rendered as an
  outline (`color: transparent; -webkit-text-stroke: 1.5px currentColor`) so the
  eye reads the filled number first. Two equal weights is a tie, and a tie is
  not a statement.
- **Negative tracking as size grows.** Large type needs `letter-spacing` around
  `-0.05em` to `-0.07em` and `line-height` under `1`. Default tracking on a
  10rem number reads as loose and amateur.
- **Mono caps for labels, never for prose.** Labels are the "what kind of thing
  is this" voice: mono, 11px floor, uppercase, `0.1–0.14em` tracking. Keep prose
  in the body face at reading size.
- **Tabular numerals on anything that changes.** A count that re-renders on a
  socket push reflows the line around it without `font-variant-numeric:
  tabular-nums`.
- **An 11px floor.** Below that, a label is decoration pretending to be content.

Copy-paste CSS for the scale: `references/anti-template-layouts/type-and-rules-css.md`.

## Rules instead of containers

A section is divided from its neighbour by **one heavy rule**, not by a border on
all four sides.

- 2px ink rule for section tops and the edge of the chrome; 1px hairline for
dividers inside a surface. Using the heavy rule as an ordinary divider makes the
page read as a form.
- **Margin column instead of card padding.** A full-width section puts its
heading and explanation in a fixed left column (~14rem) and gives the body the
whole measure. That is where the explanation lives, so the body does not need a
box.
- **Dividers from a gap, not from borders on cells.** A grid of readouts gets
`gap: 1px` over a hairline-coloured background; the gap *is* the divider. Unlike
a `border-left` on each cell, this stays correct when the grid wraps to two
columns on a phone.
- **The test:** cards are **not** banned — use them when an item is a discrete object or matches the product's design system (products, live interactive embeds, floating panels, media/ticket tiles). When dividing broad page regions, use rules or margin columns so the screen doesn't collapse into identical uniform boxes.

## One accent, earned

Pick exactly one accent hue and give it a **job**, not a mood. The clearest job
is the highlighter: it marks *live*, *you are here*, and *the number that
matters*. Nothing else.

- The accent is never a second brand colour and never a status colour.
- The accent must survive a monochrome screenshot when it carries state — a lime
  block behind a nav item does; a subtle tint does not.
- Text in the accent needs its own step. A highlighter hue usually has no
contrast as text on paper, so keep a separate darker "accent for text" token and
use the bright one for fills only.
- A highlighter block behind inline type should use
`box-decoration-break: clone` so it wraps with the line instead of breaking into
one long rectangle.

## Colour states facts; it never decorates

- **Fixed semantics.** Decide what each status colour means once (`clean` =
  slate and not praise, `failed` = coral, `error` = violet, warning = amber) and
  never reuse one for decoration. They keep their meaning across themes.
- **A status colour is a fill only on a small dot.** Everywhere else it is text
  or a left border. A status colour used as a panel fill turns a warning into
  wallpaper.
- **Absence is never a colour.** "No data yet" is hatched, dashed or outline —
  not green, not grey-that-reads-as-fine. Painting an unmeasured state as a
  healthy one is the single most damaging thing a status UI can do.
- **Colour is never the only carrier.** Pair every colour with a word, a shape
  or a hatch, so a colour-blind reader and a monochrome print get the same fact.

---

# Data geometry, charts, motion, shape

## Geometry that comes from data

A per-instance size (a bar height, a segment share, an aspect ratio) is data, so
it must not be hardcoded per component and must not be an inline `width`/`height`
in the markup.

- Pass it as a CSS custom property and let a named class read it:
`flex: var(--seg-grow, 1) 1 0`, `height: var(--bar-h, 2px)`,
`aspect-ratio: var(--media-ratio, 4 / 3)`.
- This keeps every layout decision in the stylesheet, so a restyle does not have
to hunt through components, and a lint rule that forbids inline styles or
arbitrary values does not block the work.
- Zero means absent: do not render a zero-width segment at all. A 1px sliver of a
category that has never happened is a lie about its existence.

## Charts must not let the form lie

- **Two series of wildly different magnitude means two lanes**, each with its own
scale and its own label — never one plot with a second y-axis. A dual axis on
one plot is how a chart lies; two lanes cannot, because there is nothing to
misread across them.
- **If you do scale a second series to its own peak, say so** — "(own scale)" in
the footer, both series named in the accessible name.
- **An all-zero series is an empty state, not a chart.** Five buckets at zero
render as five empty bars, which reads as "every bucket is empty" rather than
"nothing has been measured".
- **Fill sparse series before plotting.** If the API only returns buckets that
have rows, a fixed 24-slot chart fed 4 buckets puts every later value in the
wrong slot.
- **A composite chart needs a text alternative that carries the numbers.**
`role="img"` plus an accessible name listing each segment and its share — a
reader who cannot see the bar should not have to guess.

## Motion is data

Purposeful motion does three jobs on operational surfaces — never gratuitous decorative loops:

1. **Entrance choreography** — stagger a view's bands on mount so the page reads top-down in reading order. Cap the stagger so dense pages never delay interaction.
2. **Value change** — count a number to its new value when it changes, so a live update is visible instead of silently swapping digits.
3. **Stateful layout morphs** — use GSAP `Flip` or smooth transitions when filters, tabs, or panels reorder/expand so spatial continuity holds.

Nothing loops for decoration. And under `prefers-reduced-motion`, the element
must render in its **final state** — not a disabled half-state, and not a
zero-height placeholder. If your animation library's reduced-motion branch
leaves an element mid-transition, the guard is wrong.

## Sharp, not soft

Corner radius is a decision, not a default. Small radii (2–3px) read as
instrument, print and intent; 12–16px everywhere reads as the 2021 component
library that every generated UI is built from. Pick one scale and apply it
consistently — mixed radii are the fastest way to look unconsidered.

Pills are for **chips** — a small fact — not for containers, and not for
buttons whose job is a control. A pill container reads as something to click.

---

# Ground layer and anti-patterns

## The ground is one fixed layer

If the page needs atmosphere, put it in **one** fixed, `pointer-events: none`,
behind-everything layer: a dot matrix, a faint grid, a single bloom of the accent
where live data enters. Pure CSS, no JS, no repaint on scroll.

Two rules: it must dissolve before it reaches content (a mask, so it does not
compete with type), and nothing in the content may repaint it — a region given
an opaque background punches a hole in the ground, so raised regions use a
surface colour one step off the canvas instead.

## Complex Spatial Composition Primitives

```css
/* Full-bleed fluid architectural band with optional 1px inner rails (never box desktop!) */
.arch-frame {
  width: 100%;
  padding-inline: clamp(1rem, 4vw, 4rem);
}
.arch-rail {
  width: 100%;
  border-inline: 1px solid var(--hairline);
  padding-inline: clamp(1rem, 2.5vw, 2.5rem);
}

/* Zero-overflow mobile & fluid multi-device guards */
html, body { overflow-x: clip; } /* keeps position: sticky working */
.fluid-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 18rem), 1fr));
  gap: clamp(1rem, 2.5vw, 2rem);
}
.safe-col { min-width: 0; overflow-wrap: anywhere; }
.scroll-x { overflow-x: auto; max-width: 100%; -webkit-overflow-scrolling: touch; }

/* Asymmetric 5:7 split collapsing cleanly to 1 column on mobile */
.split-asym {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: clamp(1.5rem, 4vw, 4rem);
}
@media (min-width: 900px) {
  .split-asym { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); }
  .split-asym--margin { grid-template-columns: 14rem minmax(0, 1fr); }
}

/* Monumental 1px-ruled interactive typographic index row */
.type-index-row {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr) auto;
  align-items: baseline;
  gap: 1rem;
  padding-block: clamp(1.25rem, 3vw, 2.25rem);
  border-top: 1px solid var(--hairline);
}
.type-index-row:last-child { border-bottom: 1px solid var(--hairline); }

/* Sticky visual stage beside scrolling narrative rows */
.sticky-stage {
  position: sticky;
  top: 10vh;
  align-self: start;
}
```

## Anti-patterns

- Cards inside cards, and empty states as cards.
- Eight equal KPI tiles as a page's opening statement.
- A bar chart per panel because a bar chart was the component that existed.
- A second y-axis, an unlabelled scale, or a chart of all zeros.
- An accent colour used as a fill on a large surface.
- Status conveyed by colour alone; an unmeasured state painted as healthy.
- Decorative loops, or a reduced-motion branch that leaves a half-state.
- Uniform padding inside every box, so structure comes from borders.
- A gradient, a glow, or a "modern" font stack used as a substitute for a
structural decision.
- Rebuilding the palette and calling it a redesign.

### Grid Slop → Structural Fix

| Grid anti-pattern | Structural fix |
|---|---|
| 3- or 4-column equal card grid for heterogeneous content | Asymmetric split or hairline-ruled rows sized by data weight |
| Fake bento grid (arbitrary `col-span-2` filled with decorative fluff) | Spans earned strictly by distinct data density (e.g., primary timeline + compact status wire) |
| Matryoshka card-in-card nesting (borders inside borders) | Single ground + `2px` section rule + `1px` hairline or `gap-px` divider |
| Duplicate horizontal bar charts or decorative sparklines in every panel | Match each panel's form to its question (share → stacked bar, stage → path stations, time → columns/area) |
| "Quick Actions" icon-tile grid duplicating primary navigation | Contextual inline action buttons placed where the user makes the decision |
| Decorative donut/gauge for every single percentage | Plain inline numeral, or a threshold gauge only when comparing against a real target |
| Uniform archive/catalog card grid | Full-bleed `0px`-radius colored mats + sticky filter bar + deliberate editorial interrupt tiles (or thumbnail-free `1px`-ruled monumental typographic rows) |
| Floating boxed sections with disconnected edges | Continuous `1px` architectural vertical frame rails spanning sections while varying inner column splits (`65/35` → `3-col` → full-span) |

---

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

- **Tailwind v4**: put the custom classes in one `@layer components` block (or a
  `components.css`) and reference them by name; keep the tokens in plain `@theme`
  with `.dark` overrides (or in `:root` / `.dark` aliased via `@theme inline`
  when referencing those separate custom properties — never put raw color
  literals in `@theme inline`, or dark mode freezes at light values; see
  `references/design-tokens.md`). Do not assemble new colour or spacing in the
  JSX — a design lint that forbids raw values and arbitrary values will
  (correctly) reject it, and the next person will not find the decision.
- **Plain CSS**: the same, minus the theme bridge.
- **CSS-in-JS**: keep the token layer as custom properties on `:root` anyway, so
  the design survives a change of runtime.
- **Anything else**: if you cannot express the poster scale, the rules and the
  ground as custom properties, the constraint is in the tooling, not the design.

See `references/anti-template-layouts/type-and-rules-css.md` for the concrete recipes.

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
