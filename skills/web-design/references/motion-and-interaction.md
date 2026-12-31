---
name: motion-and-interaction
description: "UI animation decision framework, easing/duration tokens, CSS scroll-driven recipes, and jank fixes."
---

# Motion & Interaction Craft

Great motion is invisible when repeated and memorable when rare. Default to **zero unnecessary animation** and **native CSS before JS libraries**.

---

## 1. The UI Animation Decision Framework

Answer these four questions before writing any animation code:

### A. Should this animate at all? (Frequency Gate)
| Frequency | Decision |
|---|---|
| **100+ times/day** (keyboard shortcuts, command palette toggle) | **Never animate.** |
| **Tens of times/day** (hover rows, list navigation, tab switches) | Minimal or none. |
| **Occasional** (modals, drawers, toasts, popovers) | Standard purposeful animation. |
| **Rare / first-time** (onboarding, celebrations, hero signature) | Can add deliberate delight. |

### B. What is the purpose?
Valid purposes: **spatial consistency** (toast enters/exits same edge), **state indication** (morphing button), **feedback** (press scale confirming tap), **explanation** (showing how a feature works), or **preventing jarring cuts**. "It looks cool" is not enough on frequent UI.

### C. Which easing curve?
- **Entering / exiting UI:** strong `ease-out` (fast start = instant feedback). **Never use `ease-in` on UI enter** — it delays the initial movement when the user is watching most closely.
- **Moving / morphing on screen:** `ease-in-out`.
- **Hover / color change:** `ease`.
- **Scroll-scrubbed / marquee / progress:** `linear`.

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
}
```

### D. How fast?
| Element | Duration |
|---|---|
| Button `:active` press | `100–160ms` |
| Tooltip, small popover | `125–200ms` |
| Dropdown, menu | `200–250ms` |
| Modal, drawer, sheet | `300–450ms` |

### Craft details
- **Transitions over keyframes** for reversible states (hover, toggle, popover) so rapid re-triggers stay interruptible.
- **Never `scale(0)`.** Start entrances from `scale(0.95)` + `opacity: 0`.
- **Press feedback:** `:active { transform: scale(0.97); }`.
- **Origin:** `transform-origin` from the trigger for popovers/dropdowns; centered for modals.
- **Hover gating:** wrap hover-only styles in `@media (hover: hover)` so touch devices do not stick on hover.
- **Graceful input fallback (Experience mode):** whenever an experience uses webcam, gyro, audio, or keyboard-instrument input, ship an equivalent mouse/touch fallback and explicit orientation/capability handling.
- **Persistent state over disposable effects:** prefer motion and interaction that accumulate into visible state (progress maps, growing scenes, collected artifacts) over ephemeral particle/fade flourishes.

---

## 2. Native CSS Scroll-Driven Animations

Wrap every scroll-linked scene in this progressive-enhancement gate so older browsers and `prefers-reduced-motion: reduce` users see the complete static layout:

```css
@media (prefers-reduced-motion: no-preference) and (scripting: enabled) {
  @supports (animation-timeline: view()) and (order: sibling-index()) {
    /* scroll scenes here */
  }
}
```

*Baseline note:* Chrome/Edge 138+, Safari 26.2+, Firefox 159+ support both scroll-driven animations and `sibling-index()`.

### Key recipes (pick **one** idea per page)

1. **Reveal on arrival (sparingly — hero lines + 1–2 moments, not every block):**
   ```css
   [data-rise] { animation: rise 0.9s var(--ease-out) both paused; }
   [data-rise].is-in { animation-play-state: running; }
   @keyframes rise { from { translate: 0 40px; clip-path: inset(100% 0 0); } to { translate: 0 0; clip-path: inset(0); } }
   ```
2. **Line-by-line rise:** split heading into `.line > .line__in` spans with `--i`; animate `translate: 0 calc(108% + 0.13em) → 0 0` inside `overflow: clip`, delay `calc(var(--i) * 0.08s)`.
3. **Scroll-scrubbed brighten / scale:**
   ```css
   [data-brighten] {
     view-timeline: --brighten block;
     animation: brighten-filter, brighten-scale both linear;
     animation-timeline: --brighten;
     animation-range: cover 0% cover calc(50% - 5vh);
   }
   @keyframes brighten-filter { from { filter: brightness(.42) saturate(.6); } to { filter: brightness(1) saturate(1); } }
   @keyframes brighten-scale  { from { scale: 1.08; } to { scale: 1; } }
   ```
4. **Pinned horizontal track:** tall section (`height: calc(100svh + var(--travel))`) with `position: sticky; top: 0; height: 100svh` viewport and a `width: max-content` track translating `0 → calc(100vw - 100%)` over `contain 0% contain var(--travel)`. Measure `--travel = Math.max(0, track.scrollWidth - innerWidth)` once on resize and `document.fonts.ready`.
   - *GSAP React variant:* gate **both** JS (`gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', ...)`) and CSS (`@media (min-width: 1024px) and (prefers-reduced-motion: no-preference)`). Keep base CSS as a plain static grid so reduced-motion renders all cards with zero JS.
5. **Stacked shrinking cards:** `position: sticky; top: 12vh;` with `animation-timeline: view(); animation-range: entry 0% exit 100%;` scaling `1 → 0.9` and dimming slightly.
6. **Pile → deal:** items start rotated/offset around a pivot with `--i` / `--n` and settle to `rotate: 0; scale: 1; translate: 0 0`.
7. **Sticky photo clip-path wipe:** sticky frame beside a list of rows; each row owns a named view timeline wiping `clip-path: inset(100% 0 0 0) → inset(0)`.
8. **Grid flip wave:** tiles offset by `(row + col) * step` flipping `rotate: x 90deg → 180deg`.
9. **Wordmark split / scale:** giant wordmark shrinks or letters part as you leave the first screen.
10. **Dashed SVG marker draw:** `pathLength="1"`, `stroke-dasharray: 1`, animate `stroke-dashoffset: 1 → 0`.

### GSAP Safety Rules
- **Kill or complete intro timelines that write `textContent` before live-data updates run** — otherwise an in-flight intro tween overwrites newer realtime props.
- Gate every GSAP block on `prefers-reduced-motion` and use `useGSAP({ scope: containerRef })` cleanup in React.
- Call `clearProps: "transform,filter"` after one-shot animations so elements are not locked by inline transforms.

---

## 3. Rendering Performance & Jank Remediation

Rendering steps: **composite** (`transform`, `opacity`) < **paint** (`color`, borders, gradients, masks, filters) < **layout** (`width`, `height`, `top`, `left`, `margin`, `padding`, grid/flex).

| Priority | Rule |
|---|---|
| **Critical** | Never interleave layout reads (`getBoundingClientRect`, `offsetHeight`) and writes in the same frame. Batch reads before writes (FLIP). |
| **Critical** | Never animate layout properties continuously on large surfaces or drive animation from synchronous `scroll` events. Use `animation-timeline` or `IntersectionObserver`. |
| **Critical** | Never mix competing animation engines (e.g., CSS scroll-driven + GSAP ScrollTrigger) on the same element. |
| **High** | Default to individual `translate`, `scale`, `rotate`, and `opacity`. Pause infinite loops off-screen with `IntersectionObserver`. |
| **Medium** | Apply `will-change` temporarily and surgically — never on dozens of elements or large surfaces. |
| **Medium** | Keep `blur()` animations small (`<= 8px`), short, and one-time. Never animate large `backdrop-filter` surfaces. |

```css
/* bad */  .panel { transition: all 0.3s; }
/* good */ .panel { transition: transform 0.2s var(--ease-out), opacity 0.2s var(--ease-out); }
```
