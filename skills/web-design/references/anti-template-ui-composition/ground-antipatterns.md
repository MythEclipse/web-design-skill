# Ground layer and anti-patterns

## The ground is one fixed layer

If the page needs atmosphere, put it in **one** fixed, `pointer-events: none`,
behind-everything layer: a dot matrix, a faint grid, a single bloom of the accent
where live data enters. Pure CSS, no JS, no repaint on scroll.

Two rules: it must dissolve before it reaches content (a mask, so it does not
compete with type), and nothing in the content may repaint it — a region given
an opaque background punches a hole in the ground, so raised regions use a
surface colour one step off the canvas instead.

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
