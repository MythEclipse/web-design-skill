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

Two jobs only, both triggered by something real:

1. **Entrance order** — stagger a view's bands on mount so the page reads
   top-down in the order it is meant to be read. Cap the stagger so twelve bands
   do not make the reader wait.
2. **Value change** — count a number to its new value when it changes, so a
   live update is visible instead of silently swapping digits.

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
