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

Copy-paste CSS for the scale: `references/anti-template-ui-composition/type-and-rules-css.md`.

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
- **The test:** if a surface needs a border on all four sides, it is probably the
wrong shape. Either it is a real object (an image, an embed, a floating panel)
and may have a box — or it is a region of the page and should have a rule.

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
