---
name: architecture
description: "Single-file animated page: layers, tokens, data-* contract."
---

# Architecture of a robust single-file animated page

Observed across the 8B corpus: every site is one `index.html` (85-180 KB raw, 19-53 KB gzipped) with inline CSS and one inline script, no build step, no libraries. A GSAP twin (`index.gsap.html`) and a `nextjs/` project (Tailwind v4) may sit beside it. This file describes the structure that makes such a page maintainable by an agent.

## File layout (in one HTML file)

```
<head>  meta, title, og, favicon, preload fonts, JSON-LD
<style data-part="layers">   @layer tokens, base, atoms, layout, sections, scenes;
<style data-part="tokens">   :root { --color-1..N, --font-1..N, --radius-*, --shadow-*, --space-* }
<style data-part="base">     reset, font fallback @font-face, :focus-visible, .sr-only
<style data-part="system">   type scale (.m-text-1..N), buttons, links, fields, badges, surfaces
<style data-part="section:<id>">  one per section, plain @layer sections
<style data-part="motion">   @property --i/--n, shared keyframes, [data-motion] enter rules
<style data-part="scene:<id>">    one per animated section, inside the gate + @supports
<script data-8b-part="8b">  the inline motion kit
<body>  <header>, <section id="opening"> ... <footer>, <script type="application/ld+json">
```

- **Layers** keep cascade predictable: section styles in `sections` always beat atoms; scene animations in `scenes` win over static states.
- **Tokens** are the only place colours and fonts are defined. Restyling = editing tokens; body text contrast ≥ 4.5:1.
- **Type scale** as reusable classes (display ~62-340px, heading 36px, price 30px, quote 27px, body 20/17/15px, label 13px uppercase tracked — check the template's own `typography` tokens for exact names; `.m-text-1..N` is an older kit naming convention not present in the 106 studies). Build once, reuse in every section.
- **Fonts**: preconnect + `<link>` to Google Fonts (or self-hosted woff2) and a local fallback `@font-face` with `size-adjust`/`ascent-override` to limit layout shift.
- **One `@property` per animated custom property** (`syntax: '<number>'`, `initial-value`, `inherits` as needed) so it can interpolate.
- **Each scene is its own `<style>`** gated by the media+supports wrapper; deleting a section removes its scene block cleanly.
- **Images**: explicit `width`/`height`, `alt`, `loading="lazy"` below the fold, `fetchpriority="high"` on the opening photo, `object-position` inline where the crop matters. No `srcset` in the corpus — one sized URL (`?w=…&q=60&auto=format&fit=crop`).
- **The `8b` kit script** is a single IIFE; every feature wrapped so one failure does not break the rest; it checks the same gate as the CSS so behaviour and styles agree.

## The data-attribute contract (what the kit reads)

In shipped 8B `index.html` files the attributes carry the `data-8b-` prefix — e.g.
`data-8b-part="motion"`, `data-8b-section`, `data-8b-motion`, `data-8b-items`, `data-8b-split`,
`data-8b-fixed`, `data-8b-enter`, and the inline kit script is `<script data-8b-part="8b">`.
The table below uses the shorter authoring names (`data-*`); add the `data-8b-` prefix when
reading or editing a downloaded 8B template. Attributes marked *kit-only* are capabilities of
the kit described here but not used by the 106 `DESIGN.md` studies — verify against the actual
template before relying on them.

| Attribute | Meaning |
|---|---|
| `data-section="name"` / `data-part="section:<id>"` | section identity for box measurement base and styles (`data-8b-section` / `data-8b-part`) |
| `data-items` | children get `--i` (sibling-index − 1) and `--n` (sibling-count) (`data-8b-items`) |
| `data-fixed="N"` | marks a group whose count CSS hardcodes (nth-child rules); changing count needs CSS updates (`data-8b-fixed`) |
| `data-box="name"` / `name@section` / `name@html` | *kit-only*: measure element (or its section / html) into CSS vars: `--name-x,y,w,h,cw,ch,sw,sh,px,py` plus `-n` unitless, relative to the section (or to html for `@html`) |
| `data-motion="rise|stamp|deal|..."` | applies a named enter animation; `is-in` class starts it (`data-8b-motion`) |
| `data-enter="88%"` / `"60% toggle"` | viewport fraction where the enter fires; `toggle` reverses on leave (`data-8b-enter`) |
| `data-split="lines|words|chars"` | split text into spans with `--i`/`--n` (chars also gets a screen-reader copy) (`data-8b-split`) |
| `data-copies="N"` | *kit-only*: clone element (or its children) N times as aria-hidden/inert copies for echo effects |
| `data-bar="hide"` | *kit-only*: header hides on scroll down, shows on scroll up/focus |
| `data-placeholder` | *kit-only*: demo value to replace (phone, email, form, map, social) |
| `data-off` / `data-hidden` | *kit-only*: runtime states (paused loops, hidden bar) |
| `data-credit` | *kit-only*: "Design: 8B" footer link — keep unless the owner asks |

The measured `data-box` variables feed CSS such as `translate: calc((var(--wall-w)/2 - var(--item-x) - var(--item-w)/2) * var(--p))` — the element knows its distance to the centre of its section without hardcoded pixels. Re-measure on `ResizeObserver(body)`, `document.fonts.ready`, and `load`.

## The kit features, in order

1. `copies` — clone for echo/streak effects (remove ids, alt, fetchpriority on clones).
2. `box` — measurement into CSS vars (above); rAF-batched.
3. `wheel` — smooth mouse-wheel scroll: ease `current` toward `target` (`current += (target - current) * (1 - Math.exp(-5.3 * dt))`), `scrollTo({behavior:'instant'})`; skip ctrl, horizontal, open popovers, nested scrollables, and coarse pointers; touch stays native.
4. `enter` — elements with `data-motion` get `.is-in` when their top passes `scrollY + innerHeight * at`; rAF-throttled on scroll.
5. `split` — `Intl.Segmenter` graphemes into `span.c`/`span.w` with `--i`; lines measured by grouping children by top offset; re-split on width change.
6. `loops` — pause infinite animations in off-screen sections (`data-off`).
7. `bar` — hide-on-scroll header, reveal on scroll up or focusin.
8. popover menu, FAQ `<details>`, form submit stub (prevent default → thank-you line → reset).

## The JS/CSS boundary

- CSS does everything it can: scroll progress, staggered delays (`--i`), pinning (sticky), transforms, filters, clip-path, opacity, colour changes.
- JS only measures what CSS cannot know (track width, element offsets), decides *when* a triggered animation starts (enter), splits text, and handles interaction (menu, forms, wheel smoothing).
- No scroll event listeners doing layout reads or style writes synchronously: measure in rAF, write CSS variables, let CSS animate.

## GSAP build and framework variants

- `index.gsap.html` is the same page on GSAP 3.13 + ScrollTrigger + SplitText + Lenis (from jsDelivr). Edit one of the two files, never both. Choose GSAP only if older-browser scroll motion is required.
- `nextjs/` is the same page as a Next.js + Tailwind v4 project (for React apps / Lovable / v0 / Bolt). `tailwind/`, `react/` variants exist on the site.
- For agent prompts targeting Lovable/v0/Bolt: give the *decisions* in words + a screenshot of the live demo; those tools rebuild on their own stack and won't keep the HTML.

## File hygiene for a delivered site

Ship `index.html`, `LICENSE`, `CREDITS.md` (and `DESIGN.md` if you wrote one). Keep the header comment and `<meta name="generator">`. Do not ship `AGENTS.md`, `README.md`, `previews/`. Resolve every placeholder; delete unused stylesheet rules; run the checklist in `design-principles.md`.
