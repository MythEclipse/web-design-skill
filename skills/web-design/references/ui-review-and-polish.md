---
name: ui-review-and-polish
description: "Exact-value craft checks, anti-slop baseline, 15-dimension review, and read-only audit mode."
---

# UI Review, Polish & Exact-Value Baseline

Use this module when building, reviewing, or polishing any interface. Pick the operating mode first so review rules never contradict each other.

---

## 1. Operating Modes

- **Audit & Fix (default):** report findings in `file:line` format (or a `Before | After | Why` table), then apply minimal, targeted fixes. Output `✓ pass` for clean files.

  | Before | After | Why |
  |---|---|---|
  | `transition: all 300ms` | `transition: transform 200ms var(--ease-out)` | Animate exact compositor properties, never `all` |
  | `transform: scale(0)` | `transform: scale(0.95); opacity: 0` | Avoid elements popping out of nothing |
  | `outline-none` | `focus-visible:outline-2 focus-visible:outline-offset-2` | Preserve keyboard focus visibility (WCAG 2.4.7) |
- **Read-Only Contract Audit** (when the user explicitly asks for an audit/plan *without* code changes): never edit product source. Apply the **3-proof gate** to every candidate finding:
  1. **Contract** — cite a binding design decision, token rule, or direct contradiction within the same surface/task. ("Prefer" and repetition are not contracts.)
  2. **Runtime** — prove the cited owner/value reaches the affected surface through the traced import/render path.
  3. **Correction** — state one deterministic change naming the exact token/primitive. Drop candidates with multiple valid alternatives or invented product intent.
  - Falsify every candidate before reporting. Stop at the top 3 findings ordered by confidence and leverage, with an **Improve first** pick.

**A short complaint is a measurement request.** When the user says "the navbar looks weird" or "things are touching", do not bounce clarifying questions back — probe bounding boxes, gaps, control heights, and horizontal overflow across widths, fix the cause the numbers name, and report the numbers.

---

## 2. Exact-Value Craft Thresholds (Measured, Not Preferences)

- **Nested radius math:** `outer-radius = inner-radius + padding + border`. Past `24px` padding, treat layers as separate surfaces.
- **Content image hairline:** `1px` inset outline in `oklch(0 0 0 / 0.1)` (light) / `oklch(1 0 0 / 0.1)` (dark) — keeps light photos from melting into white surfaces without tinted neutrals.
- **Icon stroke & consistency:** match stroke weight to adjacent text weight (`1.5px` at 400 → `2.5px` at 700). One icon library per surface, `currentColor`, outline default / fill active.
- **Hit areas:** WCAG 2.5.8 AA minimum `24×24px`; target `44×44px` on touch and `40×40px` on desktop. Extend small visual icons with padding or pseudo-elements (never overlapping).
- **Focus ring:** `:focus-visible`, `2px` perimeter, `≥ 3:1` contrast against adjacent colors, never obscured by sticky headers (`scroll-margin-top`).
- **Typography floors:** body weight `≥ 400` below `18px` (weights `100–300` only at `28px+`); unitless line-height (`1.1` display, `1.2–1.3` headings, `1.5–1.6` body); measure `60–75ch`; `font-variant-numeric: tabular-nums` on changing numbers; `text-wrap: balance` on headings, `text-wrap: pretty` on body; real ellipsis `…` and curly quotes `“ ”`.
- **iOS & viewport:** inputs `≥ 16px` to prevent auto-zoom on focus; use `h-dvh` instead of `h-screen`; respect `env(safe-area-inset-*)` on fixed/full-bleed chrome.
- **Scroll & flex safety:** `overscroll-behavior: contain` on scrollable modals/drawers/sheets; `min-w-0` on flex/grid content children so truncation and `<pre>` `overflow-x-auto` work without blowing out the page width.
- **Surface & card color calibration:** separate cards from ground with `ΔL ≥ 0.025` (light) / `≥ 0.03` (dark) + `1px` alpha hairlines (`0.08–0.12`), add a dark top-edge specular rim (`inset 0 1px 0 oklch(1 0 0 / 0.08)`), keep muted ink `≥ 4.5:1` (never stack `opacity` on muted text), and protect text over photos with a directional scrim (`references/design-tokens.md`).
- **Hover gating:** wrap hover-only styles in `@media (hover: hover)`.

### Copy-Paste Craft Snippets
```css
/* Nested radius: outer = inner + padding + border */
.card { --pad: 12px; --r-inner: 8px; padding: var(--pad); border-radius: calc(var(--r-inner) + var(--pad)); }
.card > .media { border-radius: var(--r-inner); }

/* Crisp 1px inset hairline on content photos */
.photo { outline: 1px solid oklch(0 0 0 / 0.1); outline-offset: -1px; }
.dark .photo { outline-color: oklch(1 0 0 / 0.1); }

/* Extend hit area to 44x44px without shifting layout */
.icon-btn { position: relative; }
.icon-btn::after { content: ""; position: absolute; inset: -10px; }

/* Consistent focus ring + sticky-header clearance */
:focus-visible { outline: 2px solid var(--accent, currentColor); outline-offset: 2px; }
[id] { scroll-margin-top: 5rem; }
```

---

## 3. Production UI Baseline & Hard Red Flags

### Accessibility & semantics
- Native `<button>` for actions, `<a>`/`<Link>` for navigation — never `<div onClick>`.
- Icon-only buttons need `aria-label`; decorative icons need `aria-hidden="true"`.
- Every form control needs a visible `<label>` (placeholder is never a label).
- Async updates (toasts, validation) use `aria-live="polite"`; images need `alt` (or `alt=""` if decorative).
- Deep WCAG 2.2 rules and CLI scanner: `references/accessibility.md`.

### Forms, state & navigation
- Meaningful `name`, `autocomplete`, `type`, and `inputmode`; disable `spellCheck` on emails, codes, and usernames.
- **Never block paste** in `input` or `textarea`.
- Keep submit enabled until the request starts (show spinner + `…` label during request); show inline errors next to the field and focus the first invalid field on submit.
- Confirm destructive or irreversible actions with an `AlertDialog` or undo window.
- Warn before leaving with unsaved changes.
- **Keep filters, tabs, pagination, and expanded panels in URL query params**, and re-apply them when page props change (not only when the query string changes).

### Images, performance & dark mode
- Explicit `width` and `height` on `<img>` (prevents CLS); `loading="lazy"` below the fold; `fetchpriority="high"` on the hero image.
- Virtualize large lists (`> 50` items) or use `content-visibility: auto`.
- Set `color-scheme: dark` on `<html>` in dark mode, matching `<meta name="theme-color">`, with explicit `background-color` / `color` on native `<select>`.
- Format dates/numbers/currency with `Intl.DateTimeFormat` / `Intl.NumberFormat`; guard time-sensitive rendering against SSR hydration mismatches.
- Use a fixed `z-index` scale and prefer existing theme tokens over new arbitrary values.

### Always-Flag Red Flags

**Engineering & A11y:**
`user-scalable=no` / `maximum-scale=1`, `onPaste` + `preventDefault`, `transition: all`, `outline-none` without a replacement, `<div>`/`<span>` click handlers, images without dimensions, unvirtualized large lists, unlabeled inputs, icon buttons without `aria-label`, hardcoded date/number formats, unjustified `autoFocus`.

**Visual, Grid & AI-Slop:**
3-column equal icon-card grids, fake bento grids, Matryoshka card-in-card nesting, artificially boxed/framed desktop layouts wasting screen width on `1440px+`, any horizontal overflow on `320–430px` mobile, default `slate-900/800/700 + indigo-400` dark autopilot, same-color cards on same-color ground with muddy shadows, muddy mid-lightness card fills, un-scrimmed text over photos, oversimplified or monotonous layouts (consecutive sections repeating the same grid, flat single-ground brochure with zero interactive artifacts or GSAP choreography, flat `< 2.5x` type scale, or simplified stubs replacing requested complexity), hover-lift (`hover:-translate-y-1`) on static non-clickable cards, icon-in-a-tinted-squircle filler, gradient-clipped headline spans, eyebrow pills above every section heading, fade-up on every block, bare spinner-on-white loading screens when a structural skeleton or thematic boot state belongs, fake testimonials or logo clouds, and generic buzzword headlines. For concrete replacements, see `references/design-process.md` and `references/anti-template-layouts.md`.

---

## 4. 15-Dimension Visual Audit & Reduction Filter

For holistic visual polish passes, evaluate:
1. **Visual Hierarchy** — primary action obvious within 2 seconds?
2. **Spacing & Rhythm** — intentional, token-based whitespace?
3. **Typography** — clear scale, calm weights?
4. **Color** — restraint, purpose, passing contrast?
5. **Alignment & Grid** — crisp alignment, zero 1–2px drift?
6. **Components** — all states covered (hover, focus, active, disabled)?
7. **Iconography** — single cohesive set, matched weight?
8. **Motion** — purposeful, gated on reduced-motion?
9. **Empty States** — guides user to a clear first action?
10. **Loading States** — structural skeletons matching final geometry?
11. **Error States** — helpful, plain, non-hostile?
12. **Dark Mode** — designed intentionally, not naively inverted?
13. **Density** — every element earns its space?
14. **Responsiveness** — fluid across `390px` → `768px` → `1024px` → `1440px`?
15. **Accessibility** — keyboard, focus, ARIA, contrast?

**4-Question Craft Elevation Filter (Cut Slop, Maximize Depth):**
1. Is this element **generic filler/slop** (redundant card, decorative badge, hollow blurb)? → Cut it and replace with real substance or structure.
2. Does this section repeat the **same grid, cadence, or motion** as the section above it? → Redesign its spatial form and choreography.
3. Does the page feel **too simple, flat, or static**? → Elevate it with architectural framing, ground polarity contrast, multi-voice type scale, a live interactive artifact, or GSAP scroll/`Flip` choreography.
4. Does every interactive detail feel **engineered and inevitable** (focus, contrast, mobile reflow, reduced-motion, 60fps)? → Polish until it does.

**6-Point Complexity Gate (Pass Before Shipping):**
- [ ] No two adjacent sections share the same grid/column structure (`≥ 4` distinct layouts total)
- [ ] At least one intentional ground-polarity or tonal chapter shift + architectural framing (`1px` rails/rules/grain)
- [ ] Display-to-micro type contrast `≥ 3.5x` with `2–3` distinct font voices (no flat single-sans hierarchy)
- [ ] At least one real embedded interactive artifact wired to live state (not static mockups/cards)
- [ ] At least `3` distinct, choreographed motion mechanics (`GSAP 3.13+` + `Lenis` on expressive pages) gated on `prefers-reduced-motion`
- [ ] Full-screen desktop bands at `1440px`/`1920px` (never boxed/framed), bespoke scroll-aware header + asymmetric footer, and comfortable zero-overflow mobile at `360px`/`390px` (`≥ 44px` tap targets, `≥ 16px` inputs, `100dvh`)
