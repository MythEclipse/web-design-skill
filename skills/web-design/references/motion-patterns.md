---
name: motion-patterns
description: "CSS scroll-driven motion recipes and performance fixes."
---

# Motion patterns: CSS scroll-driven, no library

Every animated page in the 8B corpus runs its scroll scenes on native CSS scroll-driven animations, plus one small inline script for what CSS cannot know (measured distances, enter triggers, splitting text, smooth wheel). This file is the recipe book.

Which motion pattern is idiomatic, how many of the 106 sites use it and which example to open: `references/patterns.md` (motion table). Pick one idea, then copy its recipe from here.

Attribute names in these recipes are authoring shorthand (`data-items`, `data-enter`, `data-split`);
shipped 8B `index.html` files prefix them with `data-8b-` (`data-8b-items`, `data-8b-enter`,
`data-8b-split`). See the mapping in `references/architecture.md`.

## The gate (copy this into every page)

```css
@media (prefers-reduced-motion: no-preference) and (scripting: enabled) {
  @supports (animation-timeline: view()) and (order: sibling-index()) {
    /* every scroll scene goes here; the rest of the page is the finished static layout */
  }
}
```

- `animation-timeline: view()` — progress as the element crosses the viewport.
- `view-timeline: --name block` on a container — a named timeline; descendants animate on it with `animation-timeline: --name`; put `timeline-scope: --name` on a common ancestor so siblings can share it.
- `animation-range: cover 0% cover 50%` (or `contain 0% contain var(--travel)`) — the stretch of the timeline the keyframes cover.
- `animation-fill-mode: both` so the start state holds before the range and end state after.
- `order: sibling-index()` / `sibling-count()` drive per-item `--i` / `--n` without JS: `[data-items] > * { --i: calc(sibling-index() - 1); --n: sibling-count(); }` with `@property --i { syntax: '<number>'; inherits: true; initial-value: 0; }`.
- Browser floor: Chrome/Edge 138+, Safari 26.2+, Firefox 159+ (needs both scroll-driven animations and `sibling-index()`). Older browsers show the static finished layout — intended. Ship a GSAP build (`index.gsap.html`, GSAP 3.13 + ScrollTrigger + Lenis) only if scroll motion is required there too.

## 1. Reveal on arrival (the sparing one)

Entrance trigger in JS: add `.is-in` when element's top passes `scrollY + innerHeight * at`, where `at` comes from `data-enter="88%"` (default 0.88); `toggle` makes it reversible.

```css
[data-rise] { animation: rise 1s var(--ease-out) both paused; }
[data-rise].is-in { animation-play-state: running; }
@keyframes rise { from { translate: 0 40px; clip-path: inset(100% 0 0); } to { translate: 0 0; clip-path: inset(0); } }
```

Use for the opening headline lines and 1-2 key moments, not every block. Variants seen: `slam` (translate + scale 1→1.14→1 + opacity, 0.42-0.76s, power3-in), `stamp` (scale 1.7→1 + rotate -26deg→0, 0.6s, spring-like `linear()`), `deal` (from a side with rotation, origin 0% 100%, delay `calc(var(--i) * 0.08s)`), `post`, `slap`, `turn` (rotate).

## 2. Line-by-line rise

Split the heading into `.line > .line__in` spans (JS or `data-split="lines"`), each with `--i`. Animate `translate: 0 calc(108% + 0.1296em)` → `0 0` inside `overflow: clip`, delay `calc(0s + 0.09s * var(--i))`, ease `linear(...)` expo-out. Words variant: split on whitespace, `--i` per word, same keyframes.

## 3. Scroll-scrubbed rise / brighten / tint

Element itself is the timeline:

```css
[data-brighten] {
  view-timeline: --brighten block; view-timeline-inset: 0;
  animation: brighten-filter, brighten-scale both linear;
  animation-timeline: --brighten;
  animation-range: cover 0% cover calc(50% - 5vh);
}
@keyframes brighten-filter { from { filter: brightness(.42) saturate(.6); } to { filter: brightness(1) saturate(1); } }
@keyframes brighten-scale  { from { scale: 1.08; } to { scale: 1; } }
```

Same shape for: `grayscale(1)→grayscale(0)` tint; `scale(1.26)→1` photo drift inside a clip; a scrub-linked `--p` custom property (`@property --p { syntax: '<number>' }`, keyframes 0→1) driving any calc (rotate, translate, opacity).

## 4. Pinned horizontal track (the workhorse)

A tall section (`height: calc(100svh + var(--travel))` or `250svh`), a `position: sticky; top: 0; height: 100svh` viewport inside, and a track `width: max-content` that translates `0 → calc(100vw - 100%)` over the section's `contain` range. JS measures the track into `--travel` (scrollWidth − viewport):

```js
const track = document.querySelector('.track'), wrap = track.parentElement;
const set = () => wrap.style.setProperty('--travel', Math.max(0, track.scrollWidth - innerWidth) + 'px');
addEventListener('resize', set); document.fonts.ready.then(set); set();
```

```css
.wrap { view-timeline: --run block; }
.track { animation: track 1 linear both; animation-timeline: --run; animation-range: contain 0% contain var(--travel); }
@keyframes track { to { translate: calc(100vw - 100%) 0; } }
```

Sub-patterns seen: progress line fill (`scaleX` with `transform-origin: 0 50%` over `contain 4% → 96%`); per-panel dots lighting up with ranges `calc(var(--travel) * (0.06 + 0.84 * var(--i) / max(var(--n) - 1, 1)))`; background colour changing over the run (`switch-ground`); cards tilted/lifted by `calc((var(--i) - (var(--n)-1)/2) * ...)`; markers sliding along names.

### 4b. GSAP variant in React (pinned track + static grid fallback)

When the app already ships GSAP, a pinned horizontal rail is cleaner with ScrollTrigger than the CSS timeline, but the reduced-motion path must stay a plain grid:

- Gate BOTH engines on the same condition: JS via `gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', …)` inside `useGSAP({ scope })`, CSS via `@media (min-width: 1024px) and (prefers-reduced-motion: no-preference)`. In the base CSS the track is `display: grid; gap: 16px` (1 col, `md:` 2 cols); inside the media query switch it to `display: flex; width: max-content` and make the pin stage `display: flex; height: 100svh; justify-content: center; overflow: hidden`. Reduced motion then gets the complete grid with no JS.
- Pin the section (`pin: pinRef.current`, `scrub: true`, `end: () => '+' + (track.scrollWidth - window.innerWidth + gutter)`) and tween `x: -(track.scrollWidth - window.innerWidth + gutter)` on the track; recompute in `invalidateOnRefresh` / on resize.
- Align the first card with the page gutter: `padding-left: calc(max(0px, (100vw - 1320px) / 2) + 32px)` (same on the right), matching the container's `max-w-[1320px] px-8`.
- Soften cards cut at the viewport edges with `mask-image: linear-gradient(to right, transparent 0, #000 72px, #000 calc(100% - 72px), transparent 100%)` on the wrapper around the track (only in the pinned media query).
- Drive the progress line and counter from `onUpdate: (self) => …`: `progress.style.transform = scaleX(self.progress)` and `current.textContent = String(Math.round(self.progress * (n - 1)) + 1).padStart(2, '0')` — the counter is what makes the scroll position legible.
- Keep the track's cards equal height (`flex` default stretch) and push the lower block with `mt-auto` so dividers line up across cards.

## 5. Stacked cards that shrink

Cards `position: sticky; top: <step>` in one column; each next card covers the previous, previous scales to 0.90 and dims:

```css
.card { position: sticky; top: 12vh; }
.card { animation: card linear both; animation-timeline: view(); animation-range: entry 0% exit 100%; }
@keyframes card { to { scale: .9; filter: brightness(.85); } }
```

## 6. Pile → deal (cards/fan)

N items start rotated and offset around a pivot with `--i`/`--n`, and settle to a grid/row as the section crosses the viewport:

```css
@keyframes deal { from { rotate: var(--turn, -18deg); scale: .8; translate: var(--from-x) var(--from-y); } to { rotate: 0deg; scale: 1; translate: 0 0; } }
.wall { view-timeline: --wall block; }
.wall > li {
  animation: deal both cubic-bezier(.3333, 1, .6667, 1);
  animation-timeline: --wall;
  animation-range: cover calc(15vh + var(--i) * 0.06 / var(--run) * (50% - 20vh))
                   cover calc(15vh + (var(--i) * 0.06 + .5) / var(--run) * (50% - 20vh));
}
```

The `--run = 0.5 + (n-1)*0.06` formula staggers items so the last one finishes with the section. Positions for the pile can come from `data-box` measurements (see `architecture.md`).

## 7. Sticky photo wipe / clip-path reveal

Rows in a list each own a view timeline; a sticky frame shows the photo of the row currently in view, wiping up over the previous one:

```css
.frame { position: sticky; top: 10vh; height: 80vh; overflow: clip; }
.frame img { position: absolute; inset: 0; object-fit: cover; animation: wipe both linear; animation-timeline: --row; animation-range: cover 20% cover 60%; }
@keyframes wipe { from { clip-path: inset(100% 0 0 0); } to { clip-path: inset(0); } }
```

Also seen: opening photo splits into N strips along grid lines, each rising to fill; a round window widening from a pill; a dome rising from the bottom; blocks breaking apart; a portrait panel sliding down like a lens; dashed SVG path drawing with `stroke-dashoffset` / `--len` (`pathLength` normalised to 1).

## 8. Grid flip wave

A wall of cells (e.g. 6×6 tiles) flipping in a diagonal wave — each cell's range offset by `(row + col) * step`:

```css
.tile { animation: flip both linear; animation-timeline: --stage; animation-range: cover calc(var(--d) * 1%) cover calc(var(--d) * 1% + 18%); }
@keyframes flip { 50% { rotate: x 90deg; } 100% { rotate: x 180deg; } }
```

Same idea for 24 feeling words flipping from "fine" to a precise word; statements burning from ash grey through red to ink word-by-word (each word a span with `--i` and its own range).

## 9. Wordmark split / letters leaving

On leaving the first screen, letters of a giant wordmark slide off both sides with streaks, or a word grows so large it fills the screen (font-size/scale scrub on the section's timeline). Often paired with a `--len` attribute per display line (character count including spaces) for justified-line effects — update `--len` whenever the text changes.

## 10. Dashed marker draw

Inline SVG path with `pathLength="1"`, `stroke-dasharray: 1`, animate `stroke-dashoffset: 1 → 0` on the parent's view timeline (`animation-range: cover 10% cover 70%`), or on `.is-in` with `--len` px of path length.

## Timing and easing

- Define named `linear(...)` easings in `:root`: expo-out, power2-inout, power3-out, power3-in, a back/overshoot curve for stamps.
- Duration for triggered motion: 0.4-1.1s. Delays: `calc(var(--i) * 0.06s..0.09s)`. Scroll-scrubbed motion: `linear` or a gentle cubic-bezier(0.3333, 1, 0.6667, 1).
- `animation-fill-mode: both` everywhere; `transform: none` in the rule so the keyframes own the transform; prefer individual `translate`/`scale`/`rotate` properties over `transform`.
- Use `will-change: transform` only on the handful of elements actually scrubbing; pause loops off-screen (`data-off` → `animation-play-state: paused`).

## The inline kit (one script, no library)

~150 lines of plain JS, wrapped in `try/catch` per feature (`guard(name, fn)`), running only when the gate matches (`matchMedia('(prefers-reduced-motion: no-preference)')` and `CSS.supports('animation-timeline: view()')` and `CSS.supports('order: sibling-index()')`). Features: measure boxes into CSS variables; smooth wheel (ease toward target, skip on touch/ctrl/inside scrollable); enter trigger (IntersectionObserver + rAF scroll check → `.is-in`); split text into lines/words/chars; pause loops off-screen; hide-on-scroll header (`data-bar="hide"`); form handling. See `architecture.md` for the variable naming contract.

## Do not

- Do not add GSAP/Lenis to the native build — its scenes are already CSS; two engines fight over the same elements.
- Do not animate layout properties (width/height/top/left) on scroll; use transform/clip-path/filter/opacity.
- Do not tie more than one *idea* to the same scroll moment; one held stage at a time.
- Do not make motion the only way content appears: with reduced motion or no support the page must read in full.

---

## Performance Audit & Remediation (fixing motion jank)

Apply these rules when adding, refactoring, or auditing UI animations (CSS, WAAPI, Motion, rAF, GSAP). When reviewing a file, report violations (exact snippet), why it matters (one sentence), and a concrete minimal fix — do not migrate animation libraries unless explicitly requested.

### Rendering steps glossary

- **composite**: `transform`, `opacity`
- **paint**: `color`, borders, gradients, masks, images, filters
- **layout**: size, position, flow, grid, flex

### Rule categories by priority

| Priority | Category | Impact | Core Rules |
|---|---|---|---|
| 1 | **Never patterns** | critical | Never interleave layout reads and writes in the same frame; never animate layout continuously on large surfaces; never drive animation from `scrollTop`/`scrollY`/scroll events; no `requestAnimationFrame` loops without a stop condition; never mix competing animation systems that both measure/mutate layout. |
| 2 | **Choose the mechanism** | critical | Default to `transform` and `opacity`; use JS-driven animation only when interaction requires it; paint/layout animation is acceptable only on small, isolated surfaces; prefer downgrading technique over removing motion entirely. |
| 3 | **Measurement** | high | Measure once, then animate via `transform`/`opacity`; batch all DOM reads before writes; prefer FLIP transitions for layout-like effects. |
| 4 | **Scroll** | high | Prefer Scroll/View Timelines for scroll-linked motion; use `IntersectionObserver` for visibility and pausing; never poll scroll position; pause off-screen animations. |
| 5 | **Paint** | medium-high | Paint-triggering animation only on small isolated elements; do not animate CSS variables for transform/opacity/position or inherited CSS variables; scope animated variables locally. |
| 6 | **Layers** | medium | Use `will-change` temporarily and surgically; avoid many or large promoted layers; validate layer behavior with DevTools when performance matters. |
| 7 | **Blur & filters** | medium | Keep blur animation small (`<=8px`), short, and one-time; never animate blur continuously or on large surfaces; prefer opacity and translate. |
| 8 | **View transitions** | low | Use view transitions only for navigation-level changes; avoid for interaction-heavy or interruptible UI; treat size changes as layout-triggering. |
| 9 | **Tool boundaries** | critical | Stay within the existing animation stack; never partially migrate APIs or mix styles inside the same component. |

### Common fixes

```css
/* layout thrashing: animate transform instead of width */
/* before */ .panel { transition: width 0.3s; }
/* after */  .panel { transition: transform 0.3s; }

/* scroll-linked: use scroll-timeline instead of JS */
/* before */ window.addEventListener('scroll', () => el.style.opacity = scrollY / 500)
/* after */  .reveal { animation: fade-in linear; animation-timeline: view(); }
```

```js
// measurement: batch reads before writes (FLIP)
const first = el.getBoundingClientRect();
el.classList.add('moved');
const last = el.getBoundingClientRect();
el.style.transform = `translateX(${first.left - last.left}px)`;
requestAnimationFrame(() => { el.style.transition = 'transform 0.3s'; el.style.transform = ''; });
```
