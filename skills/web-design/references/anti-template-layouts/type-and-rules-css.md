# CSS recipes: poster type, rules, dividers, ground

Copy-paste starting points. Plain CSS with custom properties; nothing here needs
a framework. Token names are generic on purpose — map them onto whatever the
project already has.

---

## The token layer

```css
:root {
  /* Surfaces. Warm paper reads as print; cool grey reads as a spreadsheet. */
  --canvas: #f0eee4;
  --canvas-2: #e7e4d6;
  --surface: #faf9f3;

  /* Lines. Two weights, and they are not interchangeable. */
  --hairline: rgb(24 22 10 / 0.16);   /* dividers inside a surface */
  --rule: rgb(24 22 10 / 0.82);       /* section tops, chrome edges */

  /* Text. muted and faint BOTH carry real content, so both must clear 4.5:1. */
  --ink: #12120d;
  --ink-soft: #3a392e;
  --ink-muted: #5a594b;
  --ink-faint: #66655a;

  /* The earned accent: a fill and a separate text step. */
  --accent: #c8f031;        /* highlighter — fills only */
  --accent-ink: #11140a;    /* text ON the highlighter */
  --accent-text: #4a6800;   /* the accent AS text (the bright one fails here) */

  /* Fixed semantics. Never decorative. */
  --success: #4d5a68;       /* slate: no action taken is not praise */
  --danger: #c4301f;
  --warning: #8f5400;
  --error: #6d28d9;

  --radius: 2px;
}

.dark {
  --canvas: #0a0a09;
  --canvas-2: #10100e;
  --surface: #141412;
  --hairline: rgb(240 238 222 / 0.12);
  --rule: rgb(240 238 222 / 0.82);
  --ink: #f1efe4;
  --ink-soft: #c0bdad;
  --ink-muted: #8f8d7e;
  --ink-faint: #858374;
  --accent: #c8f031;
  --accent-ink: #11140a;
  --accent-text: #c8f031;   /* on a dark ground the bright hue IS the text step */
  --success: #9aa5b1;
  --danger: #ff6a52;
  --warning: #ffb454;
  --error: #b98cff;
}
```

Two traps in this layer:

- **`--color-x: var(--color-x)` is a cycle** and generates nothing. Keep the raw
  value under a different name than the alias.
- **A hardcoded foreground is only valid on one brand hue.** If the accent is
  light in one theme and dark in the other, `--on-accent` must be per-theme, and
  you must measure the ratio in both.

---

## Poster type

```css
:root {
  --text-mega: clamp(4.25rem, 2.2rem + 9.5vw, 10.5rem);
  --text-mega-md: clamp(2.75rem, 1.6rem + 4.4vw, 5.5rem);
  --text-display: clamp(2.25rem, 1.2rem + 3.6vw, 4.25rem);
  --text-title: 1.125rem;
  --text-micro: 0.6875rem;   /* 11px floor */
  --text-micro-lg: 0.75rem;
}

html { font-variant-numeric: tabular-nums; }

.mega {
  font-size: var(--text-mega);
  font-weight: 800;
  letter-spacing: -0.07em;
  line-height: 0.8;
  font-variant-numeric: tabular-nums;
}

.mega-md { font-size: var(--text-mega-md); font-weight: 800;
           letter-spacing: -0.06em; line-height: 0.88; }

/* The secondary figure of a pair: outline only, so the filled number wins. */
.ghost-numeral {
  color: transparent;
  -webkit-text-stroke: 1.5px var(--ink);
  paint-order: stroke fill;
}

/* Mono caps label voice. Never prose. */
.field-label {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: var(--text-micro);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--ink-muted);
  white-space: nowrap;   /* see the overflow note below */
}

/* The highlighter, in flow, wrapping with the line. */
.marker {
  background: var(--accent);
  color: var(--accent-ink);
  padding: 0 0.14em;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
```

**`white-space: nowrap` plus letter-spacing overflows a fixed column silently.**
A micro-size, tracked, uppercase label is the widest thing per character in the
system; in a narrow column it runs into the value beside it and nothing errors.
Measure `scrollWidth > clientWidth + 1` per element, and prefer letting the label
wrap (`white-space: normal; line-height: 1.15`) over widening the column.

---

## Sections: a rule, not a box

```css
.section {
  position: relative;
  border-top: 2px solid var(--rule);
  padding-top: 1rem;
}

/* Optional registration mark at the right end of the rule — costs one
   pseudo-element, and it says "this was laid out". */
.section::before {
  content: "+";
  position: absolute;
  top: -0.78rem;
  right: 0;
  font-family: ui-monospace, Menlo, monospace;
  font-size: 0.8125rem;
  line-height: 1;
  color: var(--ink-faint);
  background: var(--canvas);   /* masks the rule behind it */
  padding-left: 0.4rem;
}

/* Heading in a margin column, body gets the whole measure. */
.section--split {
  display: grid;
  gap: 1.25rem 2.5rem;
  grid-template-columns: 1fr;
}
@media (width >= 64rem) {
  .section--split { grid-template-columns: 14rem minmax(0, 1fr); }
}
```

Gap between sections: `space-y-16` (Tailwind) or `display: grid; gap: 4rem`.
Every section carries its own top rule, so no band needs a border.

---

## Dividers from a gap

```css
.readouts {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1px;                      /* the divider */
  background: var(--hairline);   /* the divider's colour */
  border-block: 1px solid var(--rule);
}
@media (width >= 64rem) {
  .readouts { grid-template-columns: repeat(4, minmax(0, 1fr)); }
}
.readout { background: var(--canvas); padding: 0.875rem 1rem 1rem; min-width: 0; }
```

The `gap: 1px` over a coloured ground draws the dividers, and unlike
`border-left` on every cell it stays correct when the grid wraps to two columns
on a phone. The cells must be opaque, or the ground shows through the whole cell.

---

## Chips: a small fact, not a button

```css
.chip {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.15rem 0.45rem;
  border: 1px solid var(--hairline);
  border-radius: var(--radius);
  font-family: ui-monospace, Menlo, monospace;
  font-size: var(--text-micro);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ink-soft);
  white-space: nowrap;
}

/* The verdict colour as a fill lives ONLY here: a 7px dot. */
.dot { width: 0.4375rem; height: 0.4375rem; border-radius: 50%;
       background: var(--ink-faint); flex: none; }
.dot--clean { background: var(--success); }
.dot--deleted { background: var(--danger); }
.dot--error { background: var(--error); }
.dot--live { background: var(--accent);
             box-shadow: 0 0 0 1px var(--accent-ink), 0 0 10px var(--accent-text); }
```

A filter **control** is not a chip: it needs a 44px target on touch widths and a
pressed state that survives a monochrome screenshot (a lime block, not a tint).

```css
.toggle {
  display: inline-flex; align-items: center; min-height: 2.75rem; padding: 0 0.75rem;
  border: 1px solid var(--hairline); border-radius: var(--radius);
  font: inherit; font-size: var(--text-micro-lg); letter-spacing: 0.06em;
  text-transform: uppercase; background: transparent; cursor: pointer;
  transition: background-color 0.12s ease, color 0.12s ease;
}
@media (width >= 40rem) { .toggle { min-height: 2rem; } }
.toggle[aria-pressed="true"] { background: var(--accent); color: var(--accent-ink);
                               border-color: var(--accent-ink); }
```

---

## The ground

```css
.ground {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background-image:
    radial-gradient(52rem 26rem at 8% -10%, rgb(200 240 49 / 0.32), transparent 70%),
    radial-gradient(44rem 24rem at 96% 4%, rgb(196 48 31 / 0.07), transparent 72%),
    radial-gradient(circle, rgb(24 22 10 / 0.2) 1px, transparent 1.4px);
  background-size: 100% 100%, 100% 100%, 22px 22px;
  mask-image: radial-gradient(130% 80% at 50% 0%, black 0%, transparent 76%);
}
```

Put it behind everything (`-z-10` in Tailwind, or `z-index: 0` with the content
at `1`). Nothing in the content may repaint it: an opaque `background` on a
region punches a hole in the ground, so raised regions use `--surface` one step
off the canvas.

---

## Data-driven geometry

A per-instance size is a custom property read by a named class — never an inline
`width`/`height`/`aspect-ratio` in the markup.

| Slot | Read by |
|---|---|
| `--share` | `.share-seg` (`flex: var(--share) 1 0`) |
| `--bar-h` | `.bar` (`height: var(--bar-h, 2px)`) |
| `--lane-h` | `.lane` |
| `--meter` | `.rank-fill` |
| `--gauge-pos`, `--gauge-threshold` | `.gauge-fill`, `.gauge-mark` |
| `--media-ratio` | `.media-frame` (`aspect-ratio: var(--media-ratio, 4 / 3)`) |
| `--avatar-size` | `.avatar` |

```html
<div class="share-seg" style="--share: 82"></div>
```

Keep the object literal at the markup site. Many design linters only accept a
literal they can read there; a helper that *returns* the object fails with
"dynamic style object cannot be checked". Compute the **string** in a helper and
inline the literal instead.

---

## Motion, and the reduced-motion branch

```css
.route-in { animation: route-in 0.2s cubic-bezier(0.16, 1, 0.3, 1) both; }
@keyframes route-in {
  from { opacity: 0; transform: translateY(6px); }
  to   { opacity: 1; transform: translateY(0); }
}

@media (prefers-reduced-motion: reduce) {
  .route-in { animation: none !important; }
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
  }
}
```

The important part is what the guard does: `animation: none` leaves the element at
its **final** CSS state. If the animated library is the one holding the initial
opacity, guard at the library level instead (`gsap.matchMedia()` with a
`(prefers-reduced-motion: no-preference)` query, so the animation is never
created) — a half-disabled animation is worse than none.

---

## Focus

```css
:focus-visible { outline: 2px solid var(--accent-text); outline-offset: 2px; }
```

Use the *text* accent step for the ring, not the highlighter fill: a 1.3:1 ring on
paper is not a focus indicator.
