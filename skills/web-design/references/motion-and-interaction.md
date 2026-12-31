---
name: motion-and-interaction
description: "GSAP 3.13+ choreography (ScrollTrigger, SplitText, Flip, Lenis), surface-mode posture, CSS scroll-driven recipes, and jank fixes."
---

# Motion & Interaction Craft

Match motion ambition to the **surface mode**. High-frequency UI controls should feel instant; **Persuade** and **Experience** sites deserve rich, choreographed motion (**GSAP 3.13+ + Lenis**) rather than flat, lifeless static pages.

| Surface Mode | Motion Posture | Recommended Engine |
|---|---|---|
| **Persuade** (landing, launch, brand flagship) | Rich, choreographed multi-scene narrative: masked hero arrival, scroll-pinned reveals, fluid layout morphs | **GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`) + Lenis** (or CSS scroll-driven for zero-JS static HTML) |
| **Experience** (portfolio, showcase, interactive world) | Signature kinetic worlds, SVG draw/morph, pointer physics, gesture slides, drag/throw inertia | **GSAP 3.13+ (all plugins free) + Lenis** (+ Three.js/Canvas where warranted) |
| **Operate** (dashboards, consoles, tools) | Keyboard & 100+/day actions stay instant; deliberate entrance staggers, `Flip` layout morphs, and count-ups on change | CSS transitions + **`useGSAP` / `Flip`** for stateful choreography |
| **Read** (docs, articles, specs) | Quiet precision: crisp `125–200ms` transitions, optional reading-progress indicator | Native CSS transitions / `animation-timeline` |

---

## 1. The UI Animation Decision Framework (Controls & Frequent UI)

This frequency gate governs **repeated interactive UI controls** — *not* expressive scroll choreography or brand moments on Persuade/Experience sites.

### A. Frequency Gate
| Frequency | Decision |
|---|---|
| **100+ times/day** (keyboard shortcuts, command palette toggle) | **Never animate.** |
| **Tens of times/day** (hover rows, list navigation, tab switches) | Minimal or none. |
| **Occasional** (modals, drawers, toasts, popovers) | Standard purposeful animation. |
| **Rare / first-time** (onboarding, celebrations, hero signature) | Deliberate delight & rich choreography. |

### B. Easing & Duration Tokens
- **Entering / exiting UI:** strong `ease-out` (fast start = instant feedback). **Never use `ease-in` on UI enter.**
- **Moving / morphing on screen:** `ease-in-out`.
- **Scroll-scrubbed / marquee / progress:** `linear`.

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
}
```

| Element | Duration |
|---|---|
| Button `:active` press | `100–160ms` |
| Tooltip, small popover | `125–200ms` |
| Dropdown, menu | `200–250ms` |
| Modal, drawer, sheet | `300–450ms` |

### C. Craft details
- **Transitions over keyframes** for reversible states (hover, toggle, popover) so rapid re-triggers stay interruptible.
- **Never `scale(0)`.** Start entrances from `scale(0.95)` + `opacity: 0`.
- **Press feedback:** `:active { transform: scale(0.97); }`.
- **Origin:** `transform-origin` from the trigger for popovers/dropdowns; centered for modals.
- **Hover gating:** wrap hover-only styles in `@media (hover: hover)` so touch devices do not stick on hover.
- **Graceful input fallback (Experience mode):** whenever an experience uses webcam, gyro, audio, or keyboard-instrument input, ship an equivalent mouse/touch fallback and explicit orientation/capability handling.
- **Persistent state over disposable effects:** prefer motion and interaction that accumulate into visible state (progress maps, growing scenes, collected artifacts) over ephemeral particle/fade flourishes.

---

## 2. Complex Choreography with GSAP (3.13+ — All Plugins Free)

Since GSAP 3.13, **every plugin is 100% free** (including commercial use) from the public `gsap` npm package — no Club GSAP auth token or private registry needed.

```bash
npm install gsap @gsap/react lenis
```

### A. React / Next.js Setup (`useGSAP` + `gsap.matchMedia()`)
Always run GSAP on the client inside `useGSAP` with a `scope` ref so selectors stay isolated and every tween/`ScrollTrigger` reverts cleanly on unmount. Gate animations with `gsap.matchMedia()`.

```tsx
"use client";
import { useRef } from "react";
import gsap from "gsap";
import { useGSAP } from "@gsap/react";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
import { Flip } from "gsap/Flip";

gsap.registerPlugin(useGSAP, ScrollTrigger, SplitText, Flip);

export function HeroStage() {
  const containerRef = useRef<HTMLDivElement>(null);

  useGSAP(
    () => {
      const mm = gsap.matchMedia();
      mm.add("(prefers-reduced-motion: no-preference)", () => {
        // Choreographed scenes go here; automatically reverted on cleanup/resize.
        const split = SplitText.create(".hero-title", { type: "lines", mask: "lines" });
        const tl = gsap.timeline({ defaults: { ease: "power4.out" } });
        tl.from(split.lines, { yPercent: 110, duration: 0.9, stagger: 0.08 })
          .from(".hero-media", { clipPath: "inset(100% 0% 0% 0%)", scale: 1.08, duration: 1.1 }, "-=0.55")
          .from(".hero-meta > *", { y: 18, opacity: 0, duration: 0.6, stagger: 0.06, clearProps: "transform,opacity" }, "-=0.65");
      });
    },
    { scope: containerRef }
  );

  return <section ref={containerRef}>{/* ... */}</section>;
}
```
Use `contextSafe` (returned as the second argument of `useGSAP`) when wiring click/pointer handlers that create tweens after mount.

### B. Lenis Smooth Wheel + ScrollTrigger Sync
Keep scroll position, pins, and scrub progress frame-accurate:

```ts
import Lenis from "lenis";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

const lenis = new Lenis({ smoothWheel: true });
lenis.on("scroll", ScrollTrigger.update);
const onTick = (time: number) => lenis.raf(time * 1000);
gsap.ticker.add(onTick);
gsap.ticker.lagSmoothing(0);

// Cleanup on unmount (prevents duplicate tickers in React Strict Mode / SPA routes)
return () => {
  gsap.ticker.remove(onTick);
  lenis.destroy();
};
```

### C. Six Complex Choreography Patterns

1. **Master Intro Timeline (above):** overlap beats with position offsets (`"-=0.55"`, `"<"`) so headlines, masked media, and metadata arrive as one cohesive movement instead of sequential lag.
2. **Pinned Multi-Scene ScrollTrigger / Horizontal Rail:**
   ```ts
   const track = container.querySelector<HTMLElement>(".track")!;
   const getDist = () => Math.max(0, track.scrollWidth - window.innerWidth + 64);

   gsap.to(track, {
     x: () => -getDist(),
     ease: "none",
     scrollTrigger: {
       trigger: ".pin-stage",
       pin: true,
       scrub: 1,
       end: () => `+=${getDist()}`,
       invalidateOnRefresh: true,
       onUpdate: (self) => {
         progressBar.style.transform = `scaleX(${self.progress})`;
         counterEl.textContent = String(Math.round(self.progress * (count - 1)) + 1).padStart(2, "0");
       },
     },
   });
   ```
   *Base CSS fallback:* render `.track` as a plain responsive CSS grid; switch to `display: flex; width: max-content;` only inside `@media (min-width: 1024px) and (prefers-reduced-motion: no-preference)`.
3. **Seamless Layout Morphing (`Flip`):**
   ```ts
   const state = Flip.getState(".grid-item");
   applyFilterOrLayoutChange();
   Flip.from(state, { duration: 0.6, ease: "power3.inOut", absolute: true, stagger: 0.03 });
   ```
4. **60fps Magnetic / Pointer Physics (`gsap.quickTo`):** allocate zero tweens per mousemove.
   ```ts
   const xTo = gsap.quickTo(btn, "x", { duration: 0.35, ease: "power3.out" });
   const yTo = gsap.quickTo(btn, "y", { duration: 0.35, ease: "power3.out" });
   btn.addEventListener("pointermove", (e) => {
     const r = btn.getBoundingClientRect();
     xTo((e.clientX - (r.left + r.width / 2)) * 0.25);
     yTo((e.clientY - (r.top + r.height / 2)) * 0.25);
   });
   btn.addEventListener("pointerleave", () => { xTo(0); yTo(0); });
   ```
   *(Enable only inside `matchMedia('(hover: hover) and (pointer: fine)')`.)*
5. **SVG Path Drawing, Morphing & Gesture Slides:** register `DrawSVGPlugin`, `MorphSVGPlugin`, or `Observer` from `gsap/*` for line-draw schematics, organic icon/shape morphs, and full-viewport wheel/swipe chapter transitions.
6. **Tactile Drag & Throw (`Draggable` + `InertiaPlugin`):** for interactive decks, scrubbers, knobs, and spatial canvases (`Draggable.create(el, { type: "x,y", bounds, inertia: true })`).

### D. Full-Page Multi-Scene Choreography Blueprint
Complex, high-craft sites orchestrate **distinct, non-repetitive mechanics across the full scroll arc** instead of one repeated fade effect:

1. **Act 1 — Arrival (`0–100vh`):** `SplitText` masked display line rise + overlapping clip-path media reveal + `clearProps: "transform,opacity"`.
2. **Act 2 — Depth & Scrub (Scroll):** `ScrollTrigger` (`scrub: 1`) parallax layers, image scale settle (`1.12 → 1`), and continuous `DrawSVG` / hairline progress rail.
3. **Act 3 — Pinned Showcase:** `pin: true` horizontal gallery or stacked stepped storytelling chapters with live scene index (`01 / 05`) and ground-polarity shift.
4. **Act 4 — Tactile Interaction:** `Flip` layout morphing on filters/tabs/views + `gsap.quickTo` magnetic pointer accents + `Draggable` / `Observer` interactive artifact.
5. **Global Feel:** `Lenis` smooth inertial wheel synced to `ScrollTrigger` + `gsap.matchMedia()` so `prefers-reduced-motion: reduce` still renders the full complete layout cleanly.

**Minimum bar for flagship Persuade / Experience pages:** combine **at least 3 distinct, non-colliding GSAP mechanics** across the scroll arc (e.g., masked `SplitText` arrival + scrubbed parallax/`DrawSVG` or pinned chapter + `Flip`/`quickTo`/`Draggable`).

```ts
// Scroll-linked chapter counter + clip-path sticky wipe (inside gsap.matchMedia)
gsap.utils.toArray<HTMLElement>(".chapter").forEach((ch, i, all) => {
  const media = ch.querySelector<HTMLElement>(".chapter-media");
  ScrollTrigger.create({
    trigger: ch,
    start: "top 55%",
    end: "bottom 55%",
    onEnter: () => { counterEl.textContent = `${String(i + 1).padStart(2, "0")} / ${String(all.length).padStart(2, "0")}`; },
    onEnterBack: () => { counterEl.textContent = `${String(i + 1).padStart(2, "0")} / ${String(all.length).padStart(2, "0")}`; },
  });
  if (media) {
    gsap.fromTo(media, { clipPath: "inset(100% 0 0 0)" }, {
      clipPath: "inset(0% 0 0 0)",
      ease: "none",
      scrollTrigger: { trigger: ch, start: "top 80%", end: "top 25%", scrub: 1 },
    });
  }
});
```

### E. GSAP Safety Rules
- **Kill or complete intro timelines that write `textContent` before live-data updates run** — otherwise an in-flight intro tween overwrites newer realtime props.
- Gate every GSAP block on `prefers-reduced-motion: no-preference` via `gsap.matchMedia()`.
- Call `clearProps: "transform,filter"` after one-shot animations so elements are not locked by inline transforms.
- **Never mix GSAP `ScrollTrigger` and CSS `animation-timeline` on the same element** — pick one owner per element.

---

## 3. Native CSS Scroll-Driven Animations (Zero-JS Alternative)

Use native CSS scroll-driven scenes for zero-dependency static HTML pages or simple single-axis effects. Wrap every scene in this gate so older browsers and `prefers-reduced-motion: reduce` users see the complete static layout:

```css
@media (prefers-reduced-motion: no-preference) and (scripting: enabled) {
  @supports (animation-timeline: view()) and (order: sibling-index()) {
    /* scroll scenes here */
  }
}
```

*Baseline note:* modern browsers with scroll-driven animation support also support `sibling-index()`.

### Key recipes (vary by chapter)

1. **Reveal on arrival (sparingly — key moments, not every block):**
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
5. **Stacked shrinking cards:** `position: sticky; top: 12vh;` with `animation-timeline: view(); animation-range: entry 0% exit 100%;` scaling `1 → 0.9` and dimming slightly.
6. **Pile → deal:** items start rotated/offset around a pivot with `--i` / `--n` and settle to `rotate: 0; scale: 1; translate: 0 0`.
7. **Sticky photo clip-path wipe:** sticky frame beside a list of rows; each row owns a named view timeline wiping `clip-path: inset(100% 0 0 0) → inset(0)`.
8. **Grid flip wave:** tiles offset by `(row + col) * step` flipping `rotate: x 90deg → 180deg`.
9. **Wordmark split / scale:** giant wordmark shrinks or letters part as you leave the first screen.
10. **Dashed SVG marker draw:** `pathLength="1"`, `stroke-dasharray: 1`, animate `stroke-dashoffset: 1 → 0`.

---

## 4. Rendering Performance & Jank Remediation

Rendering steps: **composite** (`transform`, `opacity`) < **paint** (`color`, borders, gradients, masks, filters) < **layout** (`width`, `height`, `top`, `left`, `margin`, `padding`, grid/flex).

| Priority | Rule |
|---|---|
| **Critical** | Never interleave layout reads (`getBoundingClientRect`, `offsetHeight`) and writes in the same frame. Batch reads before writes (FLIP). |
| **Critical** | Never animate layout properties continuously on large surfaces or drive animation from synchronous `scroll` events. Use GSAP `ScrollTrigger`, `animation-timeline`, or `IntersectionObserver`. |
| **Critical** | Never mix competing animation engines (e.g., CSS scroll-driven + GSAP `ScrollTrigger`) on the same element. |
| **High** | Default to individual `translate`, `scale`, `rotate`, and `opacity`. Pause infinite loops off-screen with `IntersectionObserver`. |
| **Medium** | Apply `will-change` temporarily and surgically — never on dozens of elements or large surfaces. |
| **Medium** | Keep `blur()` animations small (`<= 8px`), short, and one-time. Never animate large `backdrop-filter` surfaces. |

```css
/* bad */  .panel { transition: all 0.3s; }
/* good */ .panel { transition: transform 0.2s var(--ease-out), opacity 0.2s var(--ease-out); }
```
